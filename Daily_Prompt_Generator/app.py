from flask import Flask, render_template
import random

app = Flask(__name__)

def get_random_prompt():
    with open("prompts.txt", "r") as file:
        prompts = file.readlines()
    return random.choice(prompts).strip()

@app.route("/")
def home():
    prompt = get_random_prompt()
    return render_template("index.html", prompt=prompt)

if __name__ == "__main__":
    app.run(debug=True)
