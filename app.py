from flask import Flask, request, jsonify, render_template
from interviewer import read_resume, generate_questions, evaluate_answers
import os

app = Flask(__name__)

@app.route("/")
def home_page():
    return render_template("index.html")


@app.route("/generate-questions", methods=["POST"])
def questions():

    try : 
        # getting file from client, client uploads file using "key - resume"
        uploaded_file = request.files.get("resume")

        #validating file_path
        if not uploaded_file:
            return jsonify({
                "error": "File not found"
            }), 400

        file_path = uploaded_file.filename
        uploaded_file.save(file_path)
        
        #reading resume
        resume_text = read_resume(file_path)

        os.remove(file_path)
        
        #generating AI questions
        generated_questions = generate_questions(resume_text)
        return jsonify(generated_questions)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


@app.route("/evaluate-answers", methods=["POST"])
def evaluate():
    data = request.get_json()
    answers = data.get("answers")
    if not answers:
        return jsonify({
            "error" : "Please enter answers"
        }), 400

    result = evaluate_answers(answers)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)