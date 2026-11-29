import { useState } from "react";

import Choice from "../components/Play/Choice.jsx";
import { getPrediction } from "../services/ai.js";
import { useSearchParams } from "react-router";

export default function Play({}) {
    const [searchParams] = useSearchParams();

  const [moves, setMoves] = useState([]);
  const [currentPrediction, setCurrentPrediction] = useState(null);

  function addMove(newMove) {
    const newMoves = [];

    moves.forEach((move) => {
      newMoves.push(move);
    });
    newMoves.push(newMove);

    setMoves(newMoves);
  }

  async function chooseMove(moveState) {
    addMove(moveState);

    const answersQuery = searchParams.toString();
    const { prediction_state: predictionState, prediction_name: predictionName } = await getPrediction(answersQuery, moves);
    
    setCurrentPrediction(predictionName);
    addMove(predictionState);
  }

  return (
    <div className="">
      <div className="flex">
        <Choice text="Rock" image="rock.png" onClick={(e) => chooseMove(0)} />

        <Choice text="Paper" image="paper.png" onClick={(e) => chooseMove(1)} />

        <Choice
          text="Scissors"
          image="scissors.png"
          onClick={(e) => chooseMove(2)}
        />
      </div>

      {currentPrediction ?? "Choose your move"}
    </div>
  );
}
