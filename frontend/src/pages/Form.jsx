import { useNavigate, createSearchParams } from "react-router";
import IntField from "../components/Form/IntField.jsx";
import MultipleChoiceField from "../components/Form/MultipleChoiceField.jsx";
import Question from "../components/Form/Question.jsx";
import Submit from "../components/Form/Submit.jsx";

import { useState } from 'react'

export default function Form() {
  const navigate = useNavigate();

  const [answers, setAnswers] = useState({})

  function deepCopyAnswers() {
    const newAnswers = {};

    for (const answerTopic of Object.keys(answers)) {
      const answer = answers[answerTopic];

      newAnswers[answerTopic] = answer;
    }

    return newAnswers;
  }

  function setAnswer(answerTopic, e) {

    const answer = e.target.value;
    const newAnswers = deepCopyAnswers();

    newAnswers[answerTopic] = answer;

    setAnswers(newAnswers);
  }

  function onSubmit(e) {
    e.preventDefault();
    
    const query = createSearchParams(answers).toString();

    navigate(`/play?${query}`)
  }

  return (
    <main className="flex items-center justify-center h-full w-full">
      <div className="w-130 rounded-2xl h-screen bg-blue-900">
        <header className="flex flex-col items-center">
          <h3 className="text-2xl my-3 text-center">
            Improve prediction accuracy by answering the following questions
          </h3>
          <h5 className="text-blue-100 text-sm">
            These questions are optional and answers are not shared
            anywhere
          </h5>
        </header>
        <hr className="outline-blue-100 mt-3 mb-15" />

        <form onSubmit={onSubmit}>
          <div className="grid grid-cols-2 gap-8">
            <Question prompt="Enter your age" />
            <IntField 
              exampleInput= "15" 
              min = {13} 
              max = {99} 
              onChange = {e => setAnswer("age", e)}
            />

            <Question prompt="What gender are you" />
            <MultipleChoiceField
              choices={["Male", "Female", "Other"]}
              onChange = {e => setAnswer("gender", e)}
            />

            <Question prompt="Are you left or right handed" />
            <MultipleChoiceField
              choices={["Right handed", "Left handed", "Both"]}
              onChange = {e => setAnswer("dominantHand", e)}
            />

            <Question prompt="Which type of game do you prefer" />
            <MultipleChoiceField
              choices={["Strategy games", "Chance based games"]}
              onChange = {e => setAnswer("gamePreference", e)}
            />
          </div>

          <div className="mt-10 flex justify-center">
            <Submit />
          </div>

        </form>
      </div>
    </main>
  );
}
