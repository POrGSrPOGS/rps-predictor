import csv;

from data import Data;


class Seed:
    def __init__(self) -> None:
        self.rounds_to_seed = [
            [0,1,2,1,2,1,2,0],
            [0,1,2,1],
        ]
        
        self.data = Data();
        
        for rounds in self.rounds_to_seed:
            past_rounds = rounds[:-2];
            last_round = rounds[-2::];
            
            self.data.add_round(last_round, past_rounds);
                
if __name__ == "__main__":
    Seed();