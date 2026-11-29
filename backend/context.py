class Context:
    def __init__(self):
        self.answer_states = {
            "gender": {
                "male" : 0,
                "female": 1,
            },
            "dominantHand": {
                "left handed": 0,
                "right handed": 1,
            },
            "gamePreference": {
                "strategy games": 0,
                "chance based games": 1,
            },
        }
        
    def answer_needs_converting(self, topic : str) -> bool:
        return topic in self.answer_states;
    
    def get_answer_state(self, topic : str, answer : str) -> int:
        
        if not self.answer_needs_converting(answer):
            return int(answer);
        
        question_answer_states = self.answer_states[topic];
        answer_state = question_answer_states[answer];
        return answer_state;
        
    
    def get_answer_states(self, answers : dict[str, str]) -> list[int]:
        answer_states = [];
        
        for topic, answer in answers.items():
            answer_state = self.get_answer_state(topic, answer);
            answer_states.append(answer_state);
        
        return answer_states;