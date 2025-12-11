import pandas as pd

ipl_df = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\IPL.csv", low_memory=False)

wicket = pd.DataFrame(
    {
        "match_id":ipl_df["match_id"],
        "delivery_id":None,
        "dismissed_player_id":ipl_df["player_out"],
        "dismissed_bowler_id":None,
        "fielder_player_id":ipl_df["fielders"],
        "dismissed_type": ipl_df["wicket_kind"]
    }
)

wicket["wicket_id"] = wicket.index + 1

wicket.to_csv("wicket.csv", index=False)


print(wicket)