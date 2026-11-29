import tkinter as tk;
import argparse;

from benchmark import Benchmark;
from train import Train;

parser  = argparse.ArgumentParser();

parser.add_argument("--mode", choices=["test", "train"], required=True);
parser.add_argument("--user", choices=["player", "opponent"], required=False);
args = parser.parse_args();

if args.mode == "test" and args.user == None:
    parser.error("Must provide --user for testing mode")

def main() -> None:
    
    if args.mode == "test":
        
        pre_move_enabled = (args.user == "player");
        
        root = tk.Tk();
        Benchmark(root, pre_move_enabled);
        root.mainloop();
        
    elif args.mode == "train":
        Train();

if __name__ == "__main__":
    main();