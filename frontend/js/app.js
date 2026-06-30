const matchContainer = document.getElementById("matchContainer");

if(matchContainer){

    fetch("http://localhost:5000/matches")
    .then(response => response.json())
    .then(data => {

        data.forEach(match => {

            const card = document.createElement("div");

            card.className = "card";

            card.innerHTML = `
                <h2>${match.team1} vs ${match.team2}</h2>
                <p><strong>Winner:</strong> ${match.winner}</p>
            `;

            matchContainer.appendChild(card);

        });

    })
    .catch(error => {
        console.error(error);
    });

}

const playerContainer = document.getElementById("playerContainer");

if (playerContainer) {

    fetch("http://localhost:5000/players")
    .then(response => response.json())
    .then(data => {

        data.forEach(player => {

            const card = document.createElement("div");

            card.className = "card";

            card.innerHTML = `
                <h2>${player.name}</h2>
                <p>Runs: ${player.runs}</p>
                <p>Average: ${player.average}</p>
            `;

            playerContainer.appendChild(card);

        });

    })
    .catch(error => console.error(error));

}