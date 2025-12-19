import itertools
import sys
import threading
import time
import os
from openai import OpenAI

print("""
\x1b[35m
██╗     ██╗      █████╗ ███╗   ███╗ █████╗     ███████╗ ██████╗ ██╗     
██║     ██║     ██╔══██╗████╗ ████║██╔══██╗    ██╔════╝██╔═══██╗██║     
██║     ██║     ███████║██╔████╔██║███████║    ███████╗██║   ██║██║     
██║     ██║     ██╔══██║██║╚██╔╝██║██╔══██║    ╚════██║██║▄▄ ██║██║     
███████╗███████╗██║  ██║██║ ╚═╝ ██║██║  ██║    ███████║╚██████╔╝███████╗
╚══════╝╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝    ╚══════╝ ╚══▀▀═╝ ╚══════╝
\x1b[0m
""")
time.sleep(1)
print("\x1b[32mWelcome to the llama sql generator\x1b[0m")
time.sleep(1)
print("\x1b[35mMade for people like me who doesnt wanna write sql code\x1b[0m")
time.sleep(1)
context = input("First things first, input your context: ")
destination = input("Now let's set an output destination (e.g., output.sql): ")

if destination == "":
    destination = "output.sql"

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=os.getenv("OPENROUTER_API_KEY")
)

loading_finished = False

def loading_animation():
    """Displays a simple loading animation in the console."""
    spinner = itertools.cycle([
        "🙈", "🙉", "🙊"
    ])
    messages = itertools.cycle([
        "Contacting the AI overlords...  ",
        "Brewing some digital coffee...  ",
        "Teaching a robot to dream...    ",
        "Reticulating splines...         ",
        "Asking the big questions...     ",
    ])
    
    message = next(messages)
    for i, c in enumerate(itertools.cycle(spinner)):
        if loading_finished:
            break
        if i > 0 and i % 20 == 0: # Change message every 2 seconds
            message = next(messages)
        sys.stdout.write(f'\r{message}\x1b[34m{c}\x1b[0m')
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write(f'\r{" " * 40}\rDone!\n')

loading_thread = threading.Thread(target=loading_animation)
loading_thread.start()

try:
    completion = client.chat.completions.create(
      model="meta-llama/llama-3.1-405b-instruct:free",
      messages=[
        {
          "role": "user",
          "content": f"Generate SQL code based on the following context. Provide only the raw SQL code, with no markdown and ```sql``` or explanatory text. Make a table, insert the data and select all the data that gives in the context. Context: {context}"
        }
      ]
    )
finally:
    loading_finished = True
    loading_thread.join()

with open(destination, "w") as file:
    file.write(completion.choices[0].message.content)