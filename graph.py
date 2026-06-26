from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, StateGraph
from state import AgentState
import nodes
import uuid

checkpointer = MemorySaver()

config = {
    "configurable": {
        "thread_id": str(uuid.uuid4())
    }
}

workflow = StateGraph(AgentState)

workflow.add_node("initialize_study_session", nodes.initialize_study_session)
workflow.add_node("split_topic_into_blocks", nodes.split_topic_into_blocks)
workflow.add_node("explain_current_block", nodes.explain_current_block)
workflow.add_node("make_questions", nodes.make_questions)
workflow.add_node("collect_user_answers", nodes.collect_user_answers)
workflow.add_node("evaluate_answers", nodes.evaluate_answers)

workflow.add_edge(START, "initialize_study_session")
workflow.add_edge("initialize_study_session", "split_topic_into_blocks")

app = workflow.compile(checkpointer=checkpointer)
