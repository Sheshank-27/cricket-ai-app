async function askAI() {

    const question = document.getElementById("question").value;

    const response = await fetch("http://127.0.0.1:5000/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ question })
    });

    const data = await response.json();

    const answerDiv = document.getElementById("answer");
    answerDiv.innerHTML = "";

    // Text response
    if (!Array.isArray(data)) {
        answerDiv.innerHTML = `
<div class="ai-answer">
    ${marked.parse(data.answer)}
</div>
`;
        return;
    }

    // Match cards
    data.forEach(match => {
        answerDiv.innerHTML += `
            <div class="card">
                <h3>${match.team1} vs ${match.team2}</h3>
                <p><strong>Winner:</strong> ${match.winner}</p>
                <p><strong>Venue:</strong> ${match.venue}</p>
                <p><strong>Score:</strong> ${match.score}</p>
            </div>
        `;
    });
}