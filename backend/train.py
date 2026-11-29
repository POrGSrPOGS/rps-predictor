import socketio;
import time;

from data import Data;
from ai import AI;

class Train:
    def __init__(self):
        self.data = Data();
        self.ai = AI();
        self.sio = socketio.Client();

        self.sio.on("connect", handler = self.on_connect);
        self.sio.on("match_found", handler = self.on_match_found);
        self.sio.on("opponent_picked", handler = self.on_opponent_picked);
        self.sio.on("round_start", handler = self.on_round_start);
        self.sio.on("round_result", handler = self.on_round_result);
        self.sio.on("game_over", handler = self.on_game_over);
        
        self.sio.connect("https://rpsladder.com");
        self.start_game();
        self.sio.wait();

    def on_connect(self):
        print("connected");

    def on_match_found(self, data):
        print("match found");

    def on_opponent_picked(self, data):
        print("opponent event");
        

    def on_round_result(self, data):

        player_move_name = data["lastRound"]["opponentMove"];
        ai_move_name = data["lastRound"]["playerMove"];

        player_move_state = self.data.get_move_state(player_move_name);
        ai_move_state = self.data.get_move_state(ai_move_name)

        self.data.add_round(ai_move_state, player_move_state);


    def on_game_over(self, data):
        print("game over");

        self.data.clear_user_rounds();
        self.data.update_stats(data["won"]);

        time.sleep(2);
        self.start_game();
        self.data.increment_game_id();

    def on_round_start(self, data):
        print("round started");

        predicted_winning_state = self.ai.predict_best_move(self.data.get_user_rounds())
        predicted_winning_name = self.data.get_move_name(predicted_winning_state);

        self.send_move(predicted_winning_name);

    def get_client_id(self):
        id_number = self.data.get_guest_id();
        
        id = f"{id_number:06d}e5-71fd-48d1-1edb-f652e0c8a8f9";
        self.data.increment_guest_id();
        return id;

    def start_game(self):
        client_id = self.get_client_id();

        print("\nCreating account");
        print(f"Id: {client_id} \n");

        self.sio.emit("play",{"clientId": client_id});

    def send_move(self, move_name):
        self.sio.emit("move",{"move":move_name,"clientClickedAt":time.time_ns()})