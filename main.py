from langgraph.types import Command
from graph import app, config

def show_update(chunk):
    if "split_topic_into_blocks" in chunk:
        blocks = chunk["split_topic_into_blocks"].get("topic_blocks")

        if blocks:
            print("\n=== BLOQUES DEL TEMA ===")
            for i, block in enumerate(blocks, start=1):
                print(f"{i}. {block}")

    if "explain_current_block" in chunk:
        content = chunk["explain_current_block"].get("current_block_content")

        if content:
            print("\n=== EXPLICACIÓN DEL BLOQUE ===")
            print(content)

    if "evaluate_answers" in chunk:
        feedback = chunk["evaluate_answers"].get("evaluation_feedback")
        can_advance = chunk["evaluate_answers"].get("can_advance")

        print("\n=== FEEDBACK ===")

        if feedback:
            print(feedback)

        if can_advance is True:
            print("\nResultado: APROBADO. Pasas al siguiente bloque.")
        elif can_advance is False:
            print("\nResultado: NO APROBADO. Vas a repasar este bloque.")


def run_until_interrupt(input_data):
    interrupt_data = None

    for chunk in app.stream(
        input_data,
        config=config,
        stream_mode="updates"
    ):
        if "__interrupt__" in chunk:
            interrupt_data = chunk["__interrupt__"][0].value
        else:
            show_update(chunk)

    return interrupt_data


def run_study_session(topic: str):
    interrupt_data = run_until_interrupt({
        "current_topic": topic
    })

    while interrupt_data:
        print("\n=== PREGUNTAS ===")
        print(interrupt_data["message"])

        answers = []

        for index, question in enumerate(interrupt_data["questions"], start=1):
            print(f"\nPregunta {index}: {question}")
            answer = input("Tu respuesta: ")
            answers.append(answer)

        interrupt_data = run_until_interrupt(
            Command(resume=answers)
        )

    print("\nWorkflow terminado.")


if __name__ == "__main__":
    run_study_session("Gestión de escalas portuarias")