async function loadMatches() {

    const response = await fetch("http://127.0.0.1:5000/matches");

    const matches = await response.json();

    const container =
        document.getElementById("matches-container");

    container.innerHTML = "";

    matches.forEach(match => {

        container.innerHTML += `
            <div class="card">
                <h2>${match.team1} vs ${match.team2}</h2>

                <p>
                    <strong>Winner:</strong>
                    ${match.winner}
                </p>

                <p>
                    <strong>Venue:</strong>
                    ${match.venue}
                </p>

                <p>
                    <strong>Score:</strong>
                    ${match.team1_score} -
                    ${match.team2_score}
                </p>
            </div>
        `;
    });
}

loadMatches();