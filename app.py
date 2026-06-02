from flask import Flask, render_template, request, redirect, url_for
from google import genai

app = Flask(__name__)

# GEMINI API
client = genai.Client(
    api_key="Paste the api key" #everyone has unique API
)

# STORE CHAT
chats = []


# LOGIN PAGE
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        student_name = request.form["student_name"]

        return redirect(
            url_for(
                "chat",
                name=student_name
            )
        )

    return render_template("login.html")


# CHAT PAGE
@app.route("/chat/<name>", methods=["GET", "POST"])
def chat(name):

    if request.method == "POST":

        user_message = request.form["message"]

        try:

            # CAREER AI PROMPT
            prompt = f"""
            You are CareerGPT, an AI career mentor for students.

            RULES:
            - Reply like modern ChatGPT
            - Keep answers SHORT
            - Keep answers CRISP
            - Use points instead of paragraphs
            - Make answers easy to understand
            - Use emojis sometimes
            - Use headings only when useful
            - Avoid huge explanations
            - Give practical guidance
            - Sound smart and modern

            RESPONSE STYLE:
            ✅ Short points
            ✅ Clean formatting
            ✅ Sharp career advice
            ❌ Long paragraphs
            ❌ Essay style
            ❌ Textbook style

            For greetings:
            - reply casually and shortly

            Student Message:
            {user_message}
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            ai_reply = response.text

        except Exception as e:

            print("\n========= REAL ERROR =========")
            print(e)
            print("================================\n")

            ai_reply = f"""
⚠️ Error Occurred:

{str(e)}
"""

        chats.append({
            "user": user_message,
            "ai": ai_reply
        })

    return render_template(
        "dashboard.html",
        name=name,
        chats=chats
    )


# RUN APP
if __name__ == "__main__":
    app.run(debug=True)
