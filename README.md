# Asistente de Estudio con LangChain y LangGraph

Este proyecto nace como una primera puesta en practica y toma de contacto con
LangChain y LangGraph. Tambien sirve como acercamiento inicial al diseno de
sistemas basados en IA generativa, especialmente workflows educativos donde un
LLM no solo genera contenido, sino que tambien guia, pregunta, evalua y adapta
la explicacion segun el desempeno del usuario.

La aplicacion implementa un asistente de estudio interactivo. A partir de un
tema cualquiera, el sistema lo divide en varios bloques progresivos, explica el
bloque actual, genera preguntas sobre la explicacion, recoge las respuestas del
usuario y decide si puede avanzar al siguiente bloque o si debe repetir la
explicacion teniendo en cuenta los errores detectados.

## Funcionamiento

El workflow sigue este proceso:

1. El usuario proporciona un tema de estudio.
2. El LLM divide el tema en bloques o subtemas ordenados.
3. Se selecciona el primer bloque pendiente.
4. El LLM genera una explicacion del bloque actual.
5. Se generan preguntas para comprobar la comprension del usuario.
6. El usuario responde a las preguntas desde consola.
7. El LLM evalua las respuestas y genera feedback.
8. Si la puntuacion es igual o superior a 7, se avanza al siguiente bloque.
9. Si la puntuacion es inferior a 7, se repite el mismo bloque con una nueva
   explicacion adaptada al feedback anterior.
10. El workflow termina cuando se han completado todos los bloques.

## Tecnologias utilizadas

- Python
- LangChain
- LangGraph
- OpenRouter como proveedor configurado por defecto para el modelo de lenguaje
- Pydantic para estructurar las salidas del LLM
- python-dotenv para cargar variables de entorno

## Estructura del proyecto

```text
.
|-- graph.py                # Define y compila el grafo de LangGraph
|-- main.py                 # Punto de entrada para ejecutar la sesion de estudio
|-- nodes.py                # Implementa los nodos principales del workflow
|-- prompts.py              # Contiene los prompts usados por el LLM
|-- state.py                # Define el estado compartido del agente
|-- structuredOutputs.py    # Define los modelos Pydantic para salidas estructuradas
|-- prueba_modelo.py        # Script auxiliar para probar el modelo
|-- .env.example            # Ejemplo de variable de entorno necesaria
`-- .gitignore
```

## Arquitectura del workflow

El grafo se construye en `graph.py` usando `StateGraph`. Los nodos principales
estan definidos en `nodes.py`:

- `initialize_study_session`: inicializa el estado de la sesion.
- `split_topic_into_blocks`: divide el tema principal en bloques de estudio.
- `explain_current_block`: genera la explicacion del bloque actual.
- `make_questions`: crea preguntas sobre el contenido explicado.
- `collect_user_answers`: interrumpe el grafo para solicitar respuestas al usuario.
- `evaluate_answers`: evalua las respuestas, genera feedback y decide el siguiente paso.

El estado compartido se define en `state.py` mediante `AgentState`. Este estado
guarda el tema actual, los bloques generados, el indice del bloque en curso, el
contenido explicado, las preguntas, las respuestas del usuario y el resultado de
la evaluacion.

## Diagrama del grafo

```mermaid
flowchart TD
    START([START]) --> INIT[initialize_study_session]
    INIT --> SPLIT[split_topic_into_blocks]
    SPLIT --> EXPLAIN[explain_current_block]
    EXPLAIN --> QUESTIONS[make_questions]
    QUESTIONS --> COLLECT[collect_user_answers]
    COLLECT --> EVALUATE[evaluate_answers]

    EVALUATE -->|score >= 7 y quedan bloques| EXPLAIN
    EVALUATE -->|score < 7| EXPLAIN
    EVALUATE -->|todos los bloques completados| END([END])
```

El nodo `collect_user_answers` usa una interrupcion de LangGraph para pausar el
workflow, pedir las respuestas al usuario y reanudar la ejecucion con
`Command(resume=answers)`.

## Instalacion

Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone <url-del-repositorio>
cd Asistente_Estudio
```

Crea y activa un entorno virtual:

```bash
python -m venv .venv
```

En Windows:

```bash
.venv\Scripts\activate
```

En macOS/Linux:

```bash
source .venv/bin/activate
```

Instala las dependencias necesarias:

```bash
pip install langgraph langchain langchain-openrouter python-dotenv pydantic
```

## Configuracion

El proyecto necesita una API key para usar el modelo configurado mediante
OpenRouter. Esta es la configuracion incluida por defecto en el prototipo, pero
no es una limitacion del diseno: cada persona puede adaptar el proyecto para
usar el proveedor de modelos que prefiera, como OpenAI, Anthropic, Google,
Ollama u otro proveedor compatible con LangChain.

Crea un archivo `.env` a partir de `.env.example`:

```bash
cp .env.example .env
```

En Windows PowerShell tambien puedes usar:

```powershell
Copy-Item .env.example .env
```

Despues, completa la variable:

```env
MODEL_API_KEY=tu_api_key
```

El modelo se configura actualmente en `nodes.py`:

```python
model = ChatOpenRouter(
    model="openrouter/owl-alpha",
    api_key=os.getenv("MODEL_API_KEY"),
    temperature=0
)
```

Para cambiar de proveedor, basta con sustituir la inicializacion del modelo en
`nodes.py` por el cliente correspondiente y mantener la misma interfaz de uso:
`invoke(...)` y, cuando sea necesario, `with_structured_output(...)`.

## Ejecucion

Para lanzar una sesion de estudio:

```bash
python main.py
```

Por defecto, `main.py` ejecuta el workflow con el tema:

```python
run_study_session("Gestion de escalas portuarias")
```

Puedes cambiar ese texto por cualquier tema que quieras estudiar, por ejemplo:

```python
run_study_session("La IA generativa")
```

Durante la ejecucion, el programa mostrara los bloques generados, explicara el
bloque actual y pedira al usuario que responda preguntas desde la terminal.

## Logica de avance

La evaluacion se realiza con una salida estructurada que incluye:

- `evaluation_feedback`: feedback breve y concreto sobre las respuestas.
- `score`: puntuacion global de 0 a 10.

Si `score >= 7`, el usuario aprueba el bloque y pasa al siguiente. Si `score < 7`,
el sistema vuelve a explicar el mismo bloque usando el feedback anterior para
reforzar los puntos que no quedaron claros.

## Estado actual del proyecto

Este repositorio es un prototipo funcional orientado al aprendizaje y la
experimentacion con LangGraph. No pretende ser una aplicacion final, sino una
base para entender como modelar flujos con estado, interrupciones humanas,
salidas estructuradas y decisiones condicionales dentro de un sistema basado en
LLMs.

Algunas mejoras posibles serian:

- Permitir introducir el tema desde consola en lugar de modificar `main.py`.
- Guardar el progreso de la sesion en almacenamiento persistente.
- Anadir una interfaz web.
- Incluir un archivo `requirements.txt` o `pyproject.toml`.
- Mejorar el seguimiento de bloques completados.
- Anadir tests automatizados para los nodos principales.
