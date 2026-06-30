async function loadPlayers() {

    const response =
        await fetch("http://127.0.0.1:5000/players");

    const players = await response.json();

    const container =
        document.getElementById("players-container");

    container.innerHTML = "";

    players.forEach(player => {

        container.innerHTML += `
        <div class="card">
            <h2>${player.name}</h2>
            <p>Team: ${player.team}</p>
            <p>Matches: ${player.matches}</p>
            <p>Runs: ${player.runs}</p>
            <p>Average: ${player.average}</p>
        </div>
        `;
    });
}

loadPlayers();