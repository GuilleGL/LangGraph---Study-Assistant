from pydantic import BaseModel, Field
from typing import List


class TopicBlocksOutput(BaseModel):
    topic_blocks: List[str] = Field(
        description="Lista ordenada de bloques de estudio relacionados con el tema"
    )

class QuestionsOutput(BaseModel):
    current_block_questions: List[str] = Field(
        description="Lista de preguntas relacionadas con el contenido del bloque de estudio actual "
    )

class EvaluationOutput(BaseModel):
    evaluation_feedback: str = Field(
        description=(
        "Feedback breve y concreto sobre las respuestas del estudiante. "
        "Debe indicar qué ha entendido bien, qué errores ha cometido "
        "y qué debería repasar si no está preparado para avanzar."
        )
    )
    score: int = Field(
        description="Puntuación global de 0 a 10 sobre la comprensión del bloque actual."
    )