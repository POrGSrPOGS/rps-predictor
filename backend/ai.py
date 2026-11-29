from sklearn.feature_extraction import DictVectorizer;
from sklearn.tree import DecisionTreeClassifier;

from data import Data;
from scoring import Scoring;



class AI:

    def __init__(self) -> None:
        self.data = Data();
        self.scoring = Scoring();
        self.model = DecisionTreeClassifier(random_state=0);
        self.MAX_ROUNDS = 5;
        
        self.train();
    
    def format_answers(self, answers):
        
        
    def train(self):
        X, y = self.data.get_data();

        self.model.fit(X, y);

    def predict_best_move(self, past_rounds) -> int:
        
        self.train();
        
        X = list(self.data.get_round_analytics(past_rounds).values());

        opponent_probabilities = list(self.model.predict_proba([X])[0]);
        
        if (len(opponent_probabilities) > 3):
            opponent_probabilities.pop(0); # Removes probability of nothing being chosen
        
        return self.scoring.get_best_move(opponent_probabilities);