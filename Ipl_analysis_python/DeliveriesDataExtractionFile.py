import pandas as pd
ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)
deliveries_df = pd.DataFrame(
    {
        "match_id":ipl_df["match_id"],
        "inning":ipl_df["innings"],
        "over_no":ipl_df["over"],
        "ball_no":ipl_df["ball"],
        "batting_team_id": ipl_df["batting_team"],
        "bowling_team_id": ipl_df["bowling_team"],
        "striker_player_id": ipl_df["batter"],
        "non_striker_player_id" : ipl_df["non_striker"],
        "bowler_player_id":ipl_df["bowler"],
        "batsman_runs": ipl_df["runs_batter"],
        "extras": ipl_df["runs_extras"],
        "total_runs":ipl_df["runs_total"],
        "extrastype":ipl_df["extra_type"]
    }
)

deliveries_df.to_csv("deliveries.csv", index=False)
print(deliveries_df)