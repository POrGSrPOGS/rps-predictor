# The raw_games.csv format
# Purpose of raw_games.csv: Stores data that may be used to migrate data to a new rounds.csv format

# Columns:

## game_id - An incremented id to allow for linking betweeen raw_games.csv and rounds.csv

## rounds - A list made of RPS_STATES, showing [player_move, opponent_move, ...] where player_move is the AI

## result - AI/Player lost = 0, won = 1. This represents the overall result of each game