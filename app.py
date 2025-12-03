from flask import Flask, request, jsonify, session
from dotenv import load_dotenv
import openai
import os
import json

from utils.currency_functions import convert_currency, convert_to_usd

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


assistant = client.beta.assistants.create(
    name="Currency Assistant",
    instructions=(
        "You are a currency conversion assistant.\n"
        "Step 1: When the user asks a conversion question, respond ONLY in JSON like:\n"
        "{ \"function\": \"convert_currency\", \"parameters\": {\"source\": \"USD\", \"target\": \"INR\", \"amount\": 10} }\n\n"
        "Step 2: After the function result is returned to you as RESULT=xxxx, you reply in natural language.\n"
    ),
    model="gpt-4o-mini"
)

function_map = {
    "convert_currency": convert_currency,
    "convert_to_usd": convert_to_usd
}


@app.route('/convert', methods=['POST'])
def convert():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    
    thread_id = session.get("thread_id")
    if not thread_id:
        thread = client.beta.threads.create()
        thread_id = thread.id
        session["thread_id"] = thread_id

    
    client.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=user_message
    )

  
    run = client.beta.threads.runs.create_and_poll(
        thread_id=thread_id,
        assistant_id=assistant.id
    )

  
    messages = client.beta.threads.messages.list(thread_id=thread_id)
    assistant_msg = [
        m for m in messages.data if m.role == "assistant"
    ][-1].content[0].text.value


    try:
        parsed = json.loads(assistant_msg)
        func = parsed["function"]
        params = parsed["parameters"]

        result = function_map[func](**params)


        client.beta.threads.messages.create(
            thread_id=thread_id,
            role="user",
            content=f"RESULT={result}"
        )


        run2 = client.beta.threads.runs.create_and_poll(
            thread_id=thread_id,
            assistant_id=assistant.id
        )

        final_messages = client.beta.threads.messages.list(thread_id=thread_id)
        final_reply = [
            m for m in final_messages.data if m.role == "assistant"
        ][-1].content[0].text.value

        return jsonify({
            "converted_amount": result,
            "message": final_reply
        })

    except:
        return jsonify({"message": assistant_msg})


if __name__ == '__main__':
    app.run(debug=True)
