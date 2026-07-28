
import urllib.request
import json
import time

# Replace with your Ollama API token and model name
MODEL_NAME = "qwen3:1.7b"
API_URL = "http://localhost:11434/api/generate"

def build_model_response(response: str) -> str:
    return " ".join([r["response"] for r in [json.loads(r) for r in list(response.split('\n')) if r] if r["response"]])

def agent_prompt(prompt: str, model: str = MODEL_NAME):
    """Agent prompt the Ollama Qwen model via local API."""
    headers = {"Content-Type": "application/json"}
    data = {
        "model": model,
        "prompt": prompt,
        "headers": headers,
        "response_format": {"type": "text"}
    }
    try:
        with urllib.request.urlopen(API_URL, data=json.dumps(data).encode()) as response:
            return response.read().decode()
    except Exception as e:
        return f"Error: {e}"

def book_writer(book_topic: str, book_path: str) -> None:
    book_outline = build_model_response(agent_prompt(prompt=f"You will write a book about {book_topic}, generate the book title, never write emojis, never use any special characters and keep is detailed, well strcutured and full of value, cut the fluff, the book description and 25 chapters book outline for the book."))
    print(book_outline)
    with open(book_path, "w") as f:
        f.write(book_outline + "\n")

    for i in range(1, 26):
        try:
            book_chapter = build_model_response(agent_prompt(prompt=f"You write book chapters, you write only one chapter at a time. never write emojis, never use any special characters and keep is detailed, well strcutured and full of value, cut the fluff, each chapter has an introduction, multiple sections and a conclusion, each section has multiple simple math formulas to aid understanding. write the chapter {i} of {book_outline}."))
            print(book_chapter)
            with open(book_path, "a") as f:
                f.write(book_chapter + "\n")
        except Exception as e:
            print(f"Error: {e}")

def scripts_writer(scripts_topic: str, scripts_path: str) -> None:
    scripts_outline = build_model_response(agent_prompt(prompt=f"You will write a collection of scripts about {scripts_topic} in python, never write emojis, never use any special characters and keep is detailed, well strcutured and full of value, cut the fluff, write 25 scripts collection outline for the scripts collection."))
    print(scripts_outline)
    with open(scripts_path, "w") as f:
        f.write(scripts_outline + "\n")

    for i in range(1, 26):
        try:
            script = build_model_response(agent_prompt(prompt=f"You write scripts, never write emojis, you only write one script at a time. never use any special characters and keep is detailed, well strcutured and full of value, cut the fluff, each script has a class, a collection of methods, and main execution entry point. Each script is written in standard library and pure python and never use external libraries. write the script {i} of {scripts_outline}."))
            print(script)
            with open(scripts_path, "a") as f:
                f.write(script + "\n")
        except Exception as e:
            print(f"Error: {e}")

def agentic_execution(task: str, execution_path: str) -> None:
    steps = build_model_response(agent_prompt(prompt=f"Write a detailed 15-steps step-by-step procedure to execute: {task}"))
    print(steps)
    with open(execution_path, "w") as f:
        f.write(steps + "\n")

    for i in range(1, 16):
        step = build_model_response(agent_prompt(prompt=f"You write only one step results of execution at a time. Write a detailed results of step execution for the step {i} from the {steps}"))
        print(step)
        with open(execution_path, "a") as f:
            f.write(step + "\n")

if __name__ == '__main__':
    start = time.time()
    book_topic = "Formulas for a easiness of productivity, scaling output, and achieving relentless volume output."
    book_path = "books/book2.md"
    # book_writer(book_topic, book_path)

    scripts_topic = "Python scripts to make bots to manage discord community of linkedin creators and keep them engaged."
    scripts_path = "scripts/scripts1.md"
    # scripts_writer(scripts_topic, scripts_path)

    task = "Write a deep dive report on the current global economy."
    path = "agents/agent1.md"
    agentic_execution(task, path)

    compute_time = time.time() - start
    print(f"Computed in {compute_time:.2f} seconds.")