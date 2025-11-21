function predictWinner() {
    const team1 = document.getElementById('team1').value;
    const team2 = document.getElementById('team2').value;
    const toss_winner = document.getElementById('toss_winner').value;
    const toss_decision = document.getElementById('toss_decision').value;

    fetch('/predict', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({team1, team2, toss_winner, toss_decision})
    })
    .then(response => response.json())
    .then(data => {
        if(data.winner){
            document.getElementById('result').innerText = "Predicted Winner: " + data.winner;
        } else {
            document.getElementById('result').innerText = "Error: " + data.error;
        }
    });
}
