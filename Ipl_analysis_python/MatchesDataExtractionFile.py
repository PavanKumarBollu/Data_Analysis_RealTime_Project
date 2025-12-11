import pandas as pd
ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)
matches = ipl_df.drop_duplicates(subset=['match_id'])

matches_df = pd.DataFrame(
    {
        "match_id": matches["match_id"],
        "season": matches["season"],
        "city": matches["city"],
        "match_date": matches["date"],
        "venue": matches["venue"],
        "team1_id": matches["batting_team"],
        "team2_id": matches["bowling_team"],
        "toss_winner_id":None,
        "toss_decision":None,
        "winner_id":None,
        "result":None,
        "result_margin":None,
        "player_of_match":None
    }
)
matches_df.to_csv("matches.csv", index=False)
print(matches_df)


