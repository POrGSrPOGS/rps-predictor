class Analyser:
    
    def __init__(self, rounds : list[int] = []) -> None:
        self.rounds = rounds;
        
    def is_rounds_empty(self):
        return self.get_rounds_count() == 0;
    
    def get_rounds_count(self) -> int:
        return int(len(self.rounds) / 2);
    
    def get_move_count(self, team_state : int, target_move_state : int) -> int:
        count = 0;

        for i in range(team_state, len(self.rounds), 2):
            move_state = self.rounds[i];
            if (move_state == target_move_state):
                count += 1;
        
        return count;
    
    def get_move_response_count(self, team_state : int, move_state_response : int, move_state_responded_to : int) -> int:
        count = 0;
        
        # Alternate between team's moves and start 1 round ahead
        # (Two moves ahead) so there are previous moves to respond to
        for team_move_index in range(team_state + 2, len(self.rounds), 2):
            
            # Calculating other team's move last round
            
            # {
            #   [move_0] = team_0_move_2_rounds_ago,
            #   [move_1] = team_1_move_2_rounds_ago,
            
            #   [move_2] = team_0_move_last_round,
            #   [move_3] = team_1_move_last_round,
            
            #   [move_4] = team_0_move_this_round,
            #   [move_5] = team_1_move_this_round,
            # }
            
            # If team_state = 0 then team_last_move_index = [move_2]
            # so other_team_last_move_index = [move_3]
            
            # If team_state = 1 then team_last_move_index = [move_3]
            # so other_team_last_move_index = [move_2]
            
            # (team_state * 2) - 1 means:
            
            # when team_state = 0, you get (0 * 2) - 1, so (0) - 1, so -1
            # when team_state = 1, you get (1 * 2) - 1, so (2) - 1, so +1
            
            # We can use the opposite of these calculations to find other_team_last_move_index because:
            
            # when team_state = 0, other_team_last_move_index = team_last_move_index + 1
            # when team_state = 1, other_team_last_move_index = team_last_move_index - 1
            
            # so other_team_last_move_index = team_last_move_index - ((2 * team_state) - 1)
            
            # and since team_last_move_index = team_move_index - 2
            # other_team_last_move_index = team_move_index - 2 - ((2 * team_state) - 1)
            # other_team_last_move_index = team_move_index - 2 - (2 * team_state) + 1
            # other_team_last_move_index = team_move_index - 1 - (2 * team_state)
            
            # These are likely overcomplicated calculations however avoids unnecessary if statements
            
            other_team_last_move_index = team_move_index - 1 - (2 * team_state);
            other_team_last_move_state = self.rounds[other_team_last_move_index];
            
            move_state = self.rounds[team_move_index];
            
            
            if ((move_state == move_state_response) and (other_team_last_move_state == move_state_responded_to)):
                count += 1;
        
        return count;
    
    def get_first_move_state(self, team_state : int):
        if (self.is_rounds_empty()):
            return -1;
            
        first_move_index = 0;
        team_first_move_index = first_move_index + team_state;
        team_first_move_state = self.rounds[team_first_move_index];
        
        return team_first_move_state;
    
    def get_last_move_state(self, team_state : int) -> int:
        if (self.is_rounds_empty()):
            return -1;
        
        last_move_index = -1;
        offset = 1 - team_state;
        team_last_move_index = last_move_index - offset;
        team_last_move_state = self.rounds[team_last_move_index];
        
        return team_last_move_state;
        
        
        