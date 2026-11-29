from fastapi import FastAPI;
from ai import AI;
from data import Data;

app = FastAPI();
ai = AI();
data = Data();

@app.get("/predict")
def predict(age : str, gender : str, dominantHand : str , gamePreference : str, rounds : str):
    print(rounds);
    print(age, gender, dominantHand, gamePreference);
    
    roundsList = [];
    
    if rounds != "":
        strRoundsList = rounds.split(",");
    
        for strRound in strRoundsList:
            roundsList.append(int(strRound))
    
    print("rounds", roundsList);
    
    answers = {
        "age": age,
        "gender": gender,
        "dominant_hand": dominantHand,
        "game_preference": gamePreference,
    }

    prediction_state = ai.predict_best_move(answers, roundsList);
    prediction_name = data.get_move_name(prediction_state);
    
    return {
        "prediction_state": prediction_state,
        "prediction_name": prediction_name
    };