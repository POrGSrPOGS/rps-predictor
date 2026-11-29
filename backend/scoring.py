class Scoring:
    
    def __init__(self) -> None:  
        
        # Which move beats x
        self.winning_moves = {
            0: 1,
            1: 2,
            2: 0
        }
        
        # What would move x beat
        self.losing_moves = {
            0: 2,
            1: 0,
            2: 1,
        }
    
    # If you think they are going to choose x, choose y
    def get_winning_move_state(self, move_state):
        return self.winning_moves[move_state];
    
    # If you choose x, it will beat move y
    def get_losing_move_state(self, move_state):
        return self.losing_moves[move_state]
    
    def score_move(self, potential_move_state : int, opponent_probabilities: list[float]) -> float:
        """Returns a score representing how successful making that move is likely to be
        
        Args:
            potential_move_state - The move state you are considering using AGAINST your opponent
            probabilities - The chance of the player choosing each move
        """
        
        # Opponent's move state which would be beaten by your move
        beaten_move = self.get_losing_move_state(potential_move_state);
        print(opponent_probabilities, beaten_move)
        # The chance of your move state winning
        reward_probability = opponent_probabilities[beaten_move];


        # Opponent's move state which would beat your move
        beating_move = self.get_winning_move_state(potential_move_state);
        
        # The chance of your move state losing
        loss_probability = opponent_probabilities[beating_move];
        
        score = reward_probability - loss_probability;

        return score;
        
    def get_scores(self, opponent_probabilities: list[float]) -> list[float]:        
        scores = [];
        
        for move_state in range(len(opponent_probabilities)):
            score = self.score_move(move_state, opponent_probabilities);
            scores.append(score);
            
        return scores;
    
    def get_best_move(self, opponent_probabilities : list[float]) -> int:
        scores = self.get_scores(opponent_probabilities);

        best_move_score = max(scores);
        best_move_state = scores.index(best_move_score);
        
        return best_move_state;