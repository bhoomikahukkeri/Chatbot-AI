from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("OPENAI_API_KEY", "").strip()
client = OpenAI(api_key=api_key) if api_key else None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}

        if not data:
            return jsonify({"reply": "No data received."})

        user_message = str(data.get("message", "")).strip()
        mode = str(data.get("mode", "normal")).strip().lower()

        if not user_message:
            return jsonify({"reply": "Please enter a message."})

        if client is None:
            return jsonify({
                "reply": "OpenAI API key is not configured. Set OPENAI_API_KEY in your environment or .env file."
            }), 500

        system_prompt = """
        You are Butterfly AI.

        Be calm.
        Be friendly.
        Be intelligent.
        Give helpful answers.
        """

        if mode == "coding":
            system_prompt = """
            You are a Senior Software Engineer.

            - Give production-ready code
            - Explain concepts clearly
            - Help with debugging
            - Give interview-level explanations
            """
        elif mode == "study":
            system_prompt = """
            You are an expert teacher.

            - Explain step-by-step
            - Use simple language
            - Give examples
            - Make learning easy
            """
        elif mode == "interview":
            system_prompt = """
            You are a Senior Technical Interviewer.

            - Ask interview questions
            - Evaluate answers
            - Give feedback
            - Suggest improvements
            """
        elif mode == "content":
            system_prompt = """
            You are a professional content writer.

            - Write blogs
            - Create LinkedIn posts
            - Generate captions
            - Improve content quality
            """
        elif mode == "resume":
            system_prompt = """
            You are an ATS Resume Reviewer.

            - Review resumes
            - Improve ATS score
            - Suggest keywords
            - Improve professional summaries
            """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.7,
            max_tokens=1000,
        )

        bot_reply = response.choices[0].message.content or "No response returned."

        return jsonify({"reply": bot_reply})

    except Exception as e:
        print("OPENAI ERROR:", str(e))
        return jsonify({"reply": f"Error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)