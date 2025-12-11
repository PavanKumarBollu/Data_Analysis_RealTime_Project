import pandas as pd

ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)

player_table_feilds = ["bowler", "batter", "non_striker", "player_of_match", "player_out"]

players = pd.DataFrame(
    {
        "player_name":pd.unique(ipl_df[player_table_feilds].values.ravel())
    }
).dropna().reset_index(drop=True)

players["player_id"] = players.index+1

players.to_csv("players.csv", index=False)




print(players)