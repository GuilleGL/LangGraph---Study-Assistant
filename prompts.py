from typing import List


def split_topic_into_blocks_prompt(topic: str):
    prompt = f"""
        Tu tarea es dividir el siguiente tema de estudio en bloques ordenados y progresivos.

        Tema:
        {topic}

        Instrucciones:
        - Divide el tema en entre 4 y 8 bloques.
        - Cada bloque debe ser concreto y estudiable por separado.
        - Ordena los bloques de menor a mayor dificultad.
        - No incluyas explicaciones largas.
        - No incluyas introducciones ni conclusiones.
        - Devuelve la salida usando el esquema estructurado solicitado.

        Ejemplo para Redes Neuronales:
        [
            "Fundamentos de redes neuronales",
            "Perceptrón y neuronas artificiales",
            "Funciones de activación",
            "Propagación hacia adelante",
            "Función de pérdida",
            "Backpropagation",
            "Entrenamiento y optimización",
            "Evaluación del modelo"
        ]
        """
    return prompt

def explain_current_block_new_prompt(current_topic: str, current_block_topic: str, topic_blocks: List[str]):
    prompt=  f"""
    Estás ayudando a un estudiante a aprender el siguiente tema general:

    Tema general:
    {current_topic}

    Bloque actual a explicar:
    {current_block_topic}

    Lista completa y ordenada de bloques del temario:
    {topic_blocks}

    Tu tarea:
    Explica únicamente el bloque actual, sin adelantar contenido de bloques posteriores.

    Instrucciones:
    - Explica el contenido de forma clara y progresiva.
    - Asume que el estudiante está empezando.
    - Usa ejemplos sencillos.
    - Define los conceptos importantes.
    - No hagas preguntas todavía.
    - No evalúes al estudiante.
    - No incluyas ejercicios.
    - No expliques otros bloques del temario.
    - La explicación debe estar en el mismo idioma que el tema general.
    - Extensión aproximada: entre 300 y 600 palabras.

    Formato de salida:
    Devuelve únicamente la explicación del bloque actual.
    """

    return prompt

def explain_current_block_again_prompt(current_topic: str, current_block_topic: str, topic_blocks: List[str], current_block_content: str, evaluation_feedback: str):
    prompt=  f"""
    Estás ayudando a un estudiante a aprender el siguiente tema general:

    Tema general:
    {current_topic}

    Bloque actual a explicar:
    {current_block_topic}

    Lista completa y ordenada de bloques del temario:
    {topic_blocks}

    Tu tarea:
    Explica únicamente el bloque actual, sin adelantar contenido de bloques posteriores.

    Ten en cuenta que ya has evaluado al estudiante y ha suspendido, por lo que debes volver a explicar el bloque teniendo en cuenta:
    - Tu anterior explicación del bloque:
    {current_block_content}

    - Tu feedback generado en base a la evaluación:
    {evaluation_feedback}

    Instrucciones:
    - Explica el contenido de forma clara y progresiva.
    - Ten en cuenta el feedback resultante de tu evaluación al estudiante
    - Usa ejemplos sencillos.
    - Define los conceptos importantes.
    - No hagas preguntas todavía.
    - No evalúes al estudiante.
    - No incluyas ejercicios.
    - No expliques otros bloques del temario.
    - La explicación debe estar en el mismo idioma que el tema general.
    - Extensión aproximada: entre 300 y 600 palabras.

    Formato de salida:
    Devuelve únicamente la explicación del bloque actual.
    """
    return prompt

def evaluate_answer_prompt(current_block_content: str, current_block_questions: List[str], current_block_user_answers: List[str]):
    prompt= f"""
    Eres un tutor experto evaluando el aprendizaje de un estudiante.

    Contenido explicado del bloque:
    {current_block_content}

    Preguntas realizadas:
    {current_block_questions}

    Respuestas del estudiante:
    {current_block_user_answers}

    Tu tarea:
    Evalúa si el estudiante ha comprendido correctamente el bloque actual.

    Criterios de evaluación:
    - Comprensión conceptual.
    - Precisión de las respuestas.
    - Uso correcto de los términos importantes.
    - Capacidad para explicar con sus propias palabras.
    - Errores o confusiones relevantes.

    Instrucciones:
    - No seas demasiado generoso.
    - No penalices pequeños errores de redacción si la idea es correcta.
    - Da una puntuación global de 0 a 10.
    - Si las respuestas son vagas, incompletas o copiadas sin comprensión, baja la puntuación.
    - El feedback debe ser breve, concreto y útil.
    - Indica qué ha hecho bien.
    - Indica qué debe repasar.
    - Responde en el mismo idioma que las respuestas del estudiante.

    Formato:
    Devuelve únicamente la salida estructurada solicitada.
    """

    return prompt