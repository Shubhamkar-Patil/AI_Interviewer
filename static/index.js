
const form = document.getElementById("resumeForm")

form.addEventListener("submit", async function (event) {

    event.preventDefault()

    const fileInput = document.getElementById("resumeInput")

    const file = fileInput.files[0]

    const formData = new FormData()

    formData.append("resume", file)

    const response = await fetch("/generate-questions", {

        method: "POST",

        body: formData
    })

    const data = await response.json()


    // printing questions
    const questionsContainer = document.getElementById("questionsContainer")

    questionsContainer.innerHTML = ""

    data.questions.forEach((question, index) => {
        questionsContainer.innerHTML += `

        <div class="card mt-3 p-3">

            <h5>${question}</h5>

            <input 
                type="text"
                class="form-control mt-2 answerInput"
                placeholder="Enter your answer"
                data-question="${question}"
            >

        </div>
    `
    })

})

const submitBtn = document.getElementById("submitAnswersBtn")

submitBtn.addEventListener("click", async function () {

    const inputs = document.querySelectorAll(".answerInput")

    let answers = []

    inputs.forEach((input) => {

        answers.push({

            question: input.dataset.question,

            answer: input.value
        })

    })

    const response = await fetch("/evaluate-answers", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            answers: answers
        })

    })

    const data = await response.json()

    // Displaying Feedback on web
    const resultsContainer = document.getElementById("resultsContainer")

    resultsContainer.innerHTML = ""

    data.forEach((item) => {

        resultsContainer.innerHTML += `

        <div class="card mt-3 shadow p-3">

            <h5>${item.question}</h5>

            <h6 class="mt-2">
                Score: ${item.score}
            </h6>

            <p class="mt-2">
                ${item.feedback}
            </p>

        </div>
    `
    })

})