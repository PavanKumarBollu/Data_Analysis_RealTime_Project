import mysql.connector
import numpy as np
import pandas as pd


connection = mysql.connector.connect(
    host="localhost", # where is the sql server preset (server ka address) localhost means same system mai hai
    user="root",
    password = "Pav@0211",
    database="ipl_analysis"
)
cursor = connection.cursor()



matches_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\matches.csv")

matches_data = matches_data.replace({np.nan: None}) # replace all empty values with None
print(matches_data.head())


# change the date type column properly
matches_data["match_date"] = pd.to_datetime(matches_data["match_date"],errors="coerce")
# print(matches_data["match_date"])



for index, row in matches_data.iterrows():

    match_date = row["match_date"].strftime("%y-%m-%d") if pd.notnull(row["match_date"]) else None

    match_tuple = (
        row["match_id"],
        str(row["season"]) if row["season"] is not None else None,
        row["city"],
        match_date,
        row["venue"],
        row["team1_id"],
        row["team2_id"],
        None,
        None,
        None,
        None,
        None,
        None

    )

    cursor.execute("""
        INSERT INTO matches (
        match_id,
        season,
        city,
        match_date,
        venue,
        team1_id,
        team2_id,
        toss_winner_id,
        toss_decision,
        winner_id,
        result,
        result_margin,
        player_of_match
        ) values (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, match_tuple)

connection.commit()
