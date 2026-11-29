from dataclasses import dataclass;
from analyser import Analyser;

import csv;
import json;
from pathlib import Path;
from collections.abc import Iterator;

class Data:
    
    def __init__(self) -> None:
        self.MOVE_NAMES = {
            0: "rock",
            1: "paper",
            2: "scissors",
        };

        self.MOVE_STATES = {
            "rock": 0,
            "paper": 1,
            "scissors":2,
        }
        
        self.MOVE_STATE_SYMBOLS = {
            0: "r",
            1: "p",
            2: "s",
        }
        
        self.TEAM_SYMBOLS = {
            0: "pl",
            1: "op",
        }

        self.user_rounds = [];
        
        self.ROUNDS_FILE = Path("rounds.csv");
        self.IDS_FILE = Path("ids.json");
        self.STATS_FILE = Path("stats.json");
        
    def did_opponent_choose_move(self, opponent_move : int) -> bool:
        return opponent_move == -1;

    def get_stats(self) -> dict[str, int]:
        return json.loads(self.STATS_FILE.read_text(encoding="utf-8"));

    def update_stats(self, won):
        stats = self.get_stats();

        if won:
            stats["wins"] += 1;
        elif won == False:
            stats["losses"] += 1;

        self.STATS_FILE.write_text(json.dumps(stats))


    def get_move_name(self, move_state : int) -> str:
        if move_state not in self.MOVE_NAMES: return "";
    
        return self.MOVE_NAMES[move_state];

    def get_move_state(self, move_name : str) -> int:
        if move_name not in self.MOVE_STATES: return -1;
    
        return self.MOVE_STATES[move_name];

    def get_round_analytics(self, rounds : list[int] | None = None) -> dict[str, int]:
        rounds = rounds or self.get_user_rounds();
        analyser : Analyser = Analyser(rounds);
        rounds_data : dict[str, int] = { }
        
        rounds_data["rounds_c"] = analyser.get_rounds_count();
        
        for team_state in range(2):
            team_symbol : str = self.TEAM_SYMBOLS[team_state];
            
            first_move = analyser.get_first_move_state(team_state);
            rounds_data[f"{team_symbol}_first_move"] = first_move
            
            last_move = analyser.get_last_move_state(team_state);
            rounds_data[f"{team_symbol}_last_move"] = last_move;
            
            
            for move_state in range(0,3):
                move_symbol = self.MOVE_STATE_SYMBOLS[move_state];
                
                move_count = analyser.get_move_count(team_state, move_state);
                rounds_data[f"{team_symbol}_{move_symbol}_c"] = move_count;
                
                for move_state_responded_to in range(0, 3):
                    move_symbol_responded_to = self.MOVE_STATE_SYMBOLS[move_state_responded_to];
                    
                    response_count = analyser.get_move_response_count(team_state, move_state, move_state_responded_to);
                    rounds_data[f"{team_symbol}_{move_symbol}_res_to_{move_symbol_responded_to}_c"] = response_count;
        
        return rounds_data;
                    

    def add_round(self, user_move : int, opponent_move : int, past_rounds : list[int] | None = None) -> None:
        with self.ROUNDS_FILE.open(newline="") as file:
            fieldnames = next(csv.reader(file));
            
        with self.ROUNDS_FILE.open("a", newline = "") as file:            
            rounds_data = self.get_round_analytics(past_rounds);

            rounds_data["game_id"] = self.get_game_id();
            rounds_data["op_actual_move"] = opponent_move;
            
            writer = csv.DictWriter(file, fieldnames=fieldnames);
            
            writer.writerow(rounds_data);

        self.user_rounds.append(user_move);
        self.user_rounds.append(opponent_move);

    def get_data(self) -> tuple[ list[ list[int] ], list[int] ]:
        
        with self.ROUNDS_FILE.open(newline = "") as file:
            rows : Iterator[list[str]] = csv.reader(file);
            
            X : list[ list[int] ] = [];
            y : list[ int ] = [];
            
            isHeader : bool = True;

            for row in rows:
                
                if (isHeader):
                    isHeader = False;
                    continue;
                
                row.pop(0) # Remove the game_id as that is not useful for context
                
                opponent_actual_move = int(row.pop());

                y.append(opponent_actual_move) # Remove the result and add it to y so that the AI can't cheat
                
                context : list[int] = [];
                
                for feature in row:
                    context.append(int(feature));
                    
                X.append(context);
                
            
            return X, y;

    def get_user_rounds(self) -> list[int]:
        return self.user_rounds;

    def clear_user_rounds(self) -> None:
        self.user_rounds = [];

    def increment_guest_id(self) -> None:
        ids = json.loads(self.IDS_FILE.read_text());   
        ids["guest_id"] += 1;
        
        self.IDS_FILE.write_text(json.dumps(ids))

    def get_guest_id(self) -> int:
        guest_id = json.loads(self.IDS_FILE.read_text())["guest_id"]
        return guest_id;
    
    def increment_game_id(self) -> None:
        ids = json.loads(self.IDS_FILE.read_text());
        ids["game_id"] += 1;
        
        self.IDS_FILE.write_text(json.dumps(ids));
    
    def get_game_id(self) -> int:
        game_id = json.loads(self.IDS_FILE.read_text())["game_id"]
        return game_id
        
data = Data();