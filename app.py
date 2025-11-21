from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load trained model and encoder
model = pickle.load(open("ipl_model.pkl", "rb"))
team_encoder = pickle.load(open("team_encoder.pkl", "rb"))

# Load matches data to get unique teams and toss decisions
matches = pd.read_csv("matches.csv")
teams = sorted(matches['team1'].unique())
toss_decisions = ['bat', 'field']

@app.route('/')
def home():
    return render_template('index.html', teams=teams, toss_decisions=toss_decisions)

@app.route('/predict', methods=['POST'])
def predict():
    # Get inputs from form
    team1 = request.form['team1']
    team2 = request.form['team2']
    toss_winner = request.form['toss_winner']
    toss_decision = request.form['toss_decision']

    # Encode inputs
    team1_enc = team_encoder.transform([team1])[0]
    team2_enc = team_encoder.transform([team2])[0]
    toss_winner_enc = team_encoder.transform([toss_winner])[0]
    toss_decision_enc = 0 if toss_decision.lower() == 'bat' else 1

    # Prepare features
    features = [[team1_enc, team2_enc, toss_winner_enc, toss_decision_enc]]

    # Predict winner
    pred_enc = model.predict(features)[0]
    pred_winner = team_encoder.inverse_transform([pred_enc])[0]

    return render_template('index.html', teams=teams, toss_decisions=toss_decisions, prediction=pred_winner)

if __name__ == "__main__":
    app.run(debug=True)
