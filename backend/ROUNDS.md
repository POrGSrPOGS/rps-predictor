# The rounds.csv format
# This is data used to train the AI model

# Shortened terms:

## pl - player
## op - opponent
## r - rock
## p - paper
## s - scissors
## res - response
## c - count

# Columns:

## game_id - An incremented id to allow for linking betweeen rounds.csv and raw_games.csv

## previous_rounds_count - An integer count of how many rounds there have been so far

## (player/opponent)_move_counts - The frequencies of each unique move made

## (player/opponent)_(rock/paper/scissors)_response_to_(rock/paper/scissors)_count - The frequencies of each unique move made in response to what move the (opponent/player) used last round

## (player/opponent)_first_move - The move made on the first round

## (player/opponent)_last_move - The move made on the most recent round

## opponent_move - The actual move the opponent made; this is the value being predicted