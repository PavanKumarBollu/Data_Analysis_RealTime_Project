import pandas as pd

ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)


teams = pd.DataFrame(
    {
        "team_name":pd.unique(ipl_df[["batting_team", "bowling_team"]].values.ravel())
    }
).dropna().reset_index(drop=True)

teams["team_id"] = teams.index+1

teams.to_csv("teams.csv", index=False)




print(teams)