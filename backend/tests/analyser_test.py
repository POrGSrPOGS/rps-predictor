from backend.analyser import Analyser;

rounds = [0, 1, 1, 2, 0, 2, 0, 0, 1, 1];

analyser = Analyser(rounds);

def test_rounds_count():
    assert analyser.get_rounds_count() == 5, "There are 5 rounds";

def test_move_count():
    
    assert analyser.get_move_count(0, 1) == 2, "Team 0 (The player) used 1 (Paper) twice";
    assert analyser.get_move_count(1, 2) == 2, "Team 1 (The opponent) used 2 (Scissors) twice";
    
def test_move_response_count():
    
    assert analyser.get_move_response_count(0, 1, 2) == 0, "Team 0 (The player) used 1 (Paper) the round after team 1 (The opponent) used 2 (Scissors) 0 times";
    assert analyser.get_move_response_count(1, 1, 0) == 1, "Team 1 (The opponent) used 1 (Paper) the round after team 0 (The player) used 0 (Rock) 1 time";

def test_first_move_state():
    
    assert analyser.get_first_move_state(0) == 0, "Team 0 (The player) used 0 (Rock) as their first move";
    assert analyser.get_first_move_state(1) == 1, "Team 1 (The opponent) used 1 (Paper) as their second move";