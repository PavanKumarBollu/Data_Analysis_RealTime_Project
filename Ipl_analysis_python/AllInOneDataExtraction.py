import pandas as pd

ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)


teams = pd.DataFrame(
    {
        "team_name":pd.unique(ipl_df[["batting_team", "bowling_team"]].values.ravel())
    }
).dropna().reset_index(drop=True)

teams["team_id"] = teams.index+1

team_map = dict(zip(teams.team_name, teams.team_id))

# print(teams.team_name)
teams.to_csv("teams.csv", index=False)


# print(teams)


player_table_feilds = ["bowler", "batter", "non_striker", "player_of_match", "player_out"]


players = pd.DataFrame(
    {
        "player_name":pd.unique(ipl_df[player_table_feilds].values.ravel())
    }
).dropna().reset_index(drop=True)

players["player_id"] = players.index+1

players_map = dict(zip(players.player_name, players.player_id))

players.to_csv("players.csv", index=False)

# print(players_map)


matches = ipl_df.drop_duplicates(subset=['match_id'])

matches_df = pd.DataFrame(
    {
        "match_id": matches["match_id"],
        "season": matches["season"],
        "city": matches["city"],
        "match_date": matches["date"],
        "venue": matches["venue"],
        "team1_id": matches["batting_team"].map(team_map),
        "team2_id": matches["bowling_team"].map(team_map),
        "toss_winner_id":None,
        "toss_decision":None,
        "winner_id":None,
        "result":None,
        "result_margin":None,
        "player_of_match":None
    }
)
matches_df.to_csv("matches.csv", index=False)
# print(matches_df)





wicket = pd.DataFrame(
    {
        "match_id":ipl_df["match_id"],
        "delivery_id":None,
        "dismissed_player_id":ipl_df["player_out"].map(players_map),
        "dismissed_bowler_id":ipl_df["bowler"].map(players_map),
        "fielder_player_id":ipl_df["fielders"].map(players_map),
        "dismissed_type": ipl_df["wicket_kind"],
        "inning": ipl_df["innings"],
        "over_no": ipl_df["over"],
        "ball_no": ipl_df["ball"],

    }
)
wicket = wicket.dropna(subset=["dismissed_type"])


wicket["wicket_id"] = wicket.index + 1



wicket.to_csv("wicket.csv", index=False)

# print(wicket)


deliveries_df = pd.DataFrame(
    {
        "match_id":ipl_df["match_id"],
        "inning":ipl_df["innings"],
        "over_no":ipl_df["over"],
        "ball_no":ipl_df["ball"],
        "batting_team_id": ipl_df["batting_team"].map(team_map),
        "bowling_team_id": ipl_df["bowling_team"].map(team_map),
        "striker_player_id": ipl_df["batter"].map(players_map),
        "non_striker_player_id" : ipl_df["non_striker"].map(players_map),
        "bowler_player_id":ipl_df["bowler"].map(players_map),
        "batsman_runs": ipl_df["runs_batter"],
        "extras": ipl_df["runs_extras"],
        "total_runs":ipl_df["runs_total"],
        "extrastype":ipl_df["extra_type"]
    }
)

deliveries_df.to_csv("deliveries.csv", index=False)
# print(deliveries_df)