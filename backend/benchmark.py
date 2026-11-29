import tkinter as tk;
from ai import AI;
from data import Data;

class Benchmark:

    def __init__(self, root: tk.Tk, pre_move_enabled: bool):
        self.pre_move_enabled = pre_move_enabled;
        
        self.root = root;
        root.title("Rock Paper Scissors Predictor");

        self.ai = AI();
        self.data = Data();
        self.rounds = [];

        if self.pre_move_enabled:
            self.prompt = tk.Label(root, text="Select the move they made");
            self.choice = tk.Label(root, text="They chose...");
            
        else:
            self.prompt = tk.Label(root, text="Choose your move");
            self.choice = tk.Label(root, text="");
            
        self.prompt.pack(padx = 16, pady = 8);

        self.create_move_button(0);
        self.create_move_button(1);
        self.create_move_button(2);

        
        self.choice.pack(padx = 16, pady = 8);

        self.feedback = tk.Label(root, text="");
        self.feedback.pack(padx = 16, pady = 8);
        
        if self.pre_move_enabled:
            self.predicted_winning_state = self.display_prediction();
        else:
            self.predicted_winning_state = None;

    def create_move_button(self, move_state: int):
        send_move = lambda: self.choose_move(move_state);
        move_name = self.data.get_move_name(move_state);

        tk.Button(self.root, text = move_name, command = send_move).pack();
        
    def display_prediction(self):
        predicted_winning_state = self.ai.predict_best_move(self.data.get_user_rounds());
        predicted_winning_name = self.data.get_move_name(predicted_winning_state);
        
        if self.pre_move_enabled:
            self.feedback.config(text = f"AI thinks you should choose {predicted_winning_name}");
        
        else:
            self.feedback.config(text = f"AI chose {predicted_winning_name}");
            
        return predicted_winning_state;

    def choose_move(self, user_move_state: int):                              
        user_move_name = self.data.get_move_name(user_move_state);

        predicted_winning_state = self.predicted_winning_state or self.display_prediction();

        self.data.add_round(predicted_winning_state, user_move_state);
        
        if self.pre_move_enabled: # Predict for next round
            self.predicted_winning_state = self.display_prediction();
            
        else:
            self.choice.config(text = f"You chose {user_move_name}")


