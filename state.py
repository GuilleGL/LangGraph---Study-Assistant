from typing import TypedDict, Literal, List

class AgentState(TypedDict):
    #Tema que estamos estudiando
    current_topic: str

    topic_blocks: List[str] | None #Bloques de contenido en los que hemos dividido el tema principal

    current_block_index: int

    current_block_content: str | None #Bloque de contenido completo que estamos tratando actualmente

    current_block_questions: List[str] | None #Preguntas generadas sobre el bloque de contenido actual

    current_block_user_answers: List[str] | None #Respuestas del usuario a las preguntas generadas

    evaluation_feedback: str
    can_advance: bool | None


    # Metadatos
    draft_response: str | None
    messages: list[str] | None