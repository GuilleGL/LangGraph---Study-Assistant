from typing import Literal
from langgraph.types import interrupt, Command
from langgraph.graph import END
from langchain_openrouter import ChatOpenRouter
from state import AgentState
from structuredOutputs import TopicBlocksOutput, QuestionsOutput, EvaluationOutput
import prompts
import os
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(
    model= "openrouter/owl-alpha",
    api_key=os.getenv("MODEL_API_KEY"),
    temperature=0
)

def initialize_study_session(state: AgentState) -> AgentState:
    topic = state.get("current_topic")

    if not topic:
        raise ValueError("No current topic provided.")

    return {
        "current_topic": topic,
        "topic_blocks": None,
        "current_block_index": None,
        "current_block_content": None,
        "current_block_questions": None,
        "current_block_user_answers": None,
        "evaluation_result": None,
        "evaluation_feedback": None,
        "can_advance": True,
        "completed_blocks": None,
    }

def split_topic_into_blocks(state: AgentState) -> Command[Literal["explain_current_block"]]:
    topic = state.get("current_topic")

    prompt= prompts.split_topic_into_blocks_prompt(topic)

    modelStructured = model.with_structured_output(TopicBlocksOutput)

    result = modelStructured.invoke(prompt)

    return Command(
        update={"topic_blocks": result.topic_blocks, "current_block_index": 0},
        goto="explain_current_block"
    )

def explain_current_block(state: AgentState) -> Command[Literal["make_questions"]]:
    topic_blocks = state.get("topic_blocks")
    current_block_index = state.get("current_block_index", 0)

    if not topic_blocks:
        raise ValueError("No topic blocks available.")

    if current_block_index >= len(topic_blocks):
        raise ValueError("Current block index is out of range.")

    current_block_topic = topic_blocks[current_block_index]

    if  state["can_advance"] == True:
        prompt = prompts.explain_current_block_new_prompt(state["current_topic"], current_block_topic, state["topic_blocks"])
    else:
        prompt = prompts.explain_current_block_again_prompt(state["current_topic"], current_block_topic, state["topic_blocks"], state["current_block_content"], state["evaluation_feedback"])

    result = model.invoke(prompt)

    return Command(
        update={"current_block_content": result.content},
        goto="make_questions"
    )

def make_questions(state: AgentState) -> Command[Literal["collect_user_answers"]]:
    current_block_content = state.get("current_block_content")

    if not current_block_content:
        raise ValueError("No current block content available.")

    structured_model = model.with_structured_output(QuestionsOutput)

    prompt = f"""
    Eres un tutor experto evaluando si un estudiante ha entendido una explicación.

    Contenido del bloque actual:
    {current_block_content}

    Tu tarea:
    Genera exactamente 4 preguntas para comprobar si el estudiante ha entendido el contenido.

    Instrucciones:
    - Las preguntas deben basarse únicamente en el contenido proporcionado.
    - No preguntes sobre temas que no aparezcan en el contenido.
    - Haz preguntas claras y concretas.
    - Mezcla preguntas conceptuales y prácticas.
    - No incluyas las respuestas.
    - No añadas explicaciones.
    - Las preguntas deben estar en el mismo idioma que el contenido.

    Formato:
    Devuelve únicamente la lista de preguntas.
    """

    result = structured_model.invoke(prompt)

    return Command(
        update={
            "current_block_questions": result.current_block_questions,
            "current_block_user_answers": []
        },
        goto="collect_user_answers"
    )

def collect_user_answers(state: AgentState) -> Command[Literal["evaluate_answers"]]:
    questions = state.get("current_block_questions")

    if not questions:
        raise ValueError("No questions available.")

    user_answers = interrupt({
        "message": "Responde a las siguientes preguntas:",
        "questions": questions
    })

    return Command(
        update={
            "current_block_user_answers": user_answers
        },
        goto="evaluate_answers"
    )

def evaluate_answers(state: AgentState) -> Command[Literal["explain_current_block","__end__"]]:
    prompt = prompts.evaluate_answer_prompt(state["current_block_content"], state["current_block_questions"], state["current_block_user_answers"])

    structured_model = model.with_structured_output(EvaluationOutput)

    result = structured_model.invoke(prompt)

    can_advance = result.score >=7

    goto="explain_current_block"

    current_block_index = state["current_block_index"]

    if(can_advance):
        current_block_index += 1

    if(current_block_index >= len(state["topic_blocks"])):
        goto=END

    return Command(
        update={"current_block_index": current_block_index,"evaluation_feedback": result.evaluation_feedback, "can_advance": can_advance},
        goto=goto
    )
