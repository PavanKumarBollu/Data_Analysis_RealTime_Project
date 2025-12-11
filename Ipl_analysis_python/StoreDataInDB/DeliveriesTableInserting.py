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

cursor.execute("select database()")
print(cursor.fetchone())



deliveries_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\deliveries.csv")

deliveries_data =deliveries_data.replace({np.nan: None}) # replace all empty values with None
print(deliveries_data)

for index, row in deliveries_data.iterrows():

    deliveries_tuple = (
        row["match_id"],
        row['inning'],
        row["over_no"],
        row["ball_no"],
        row["batting_team_id"],
        row["bowling_team_id"],
        row["striker_player_id"],
        row["non_striker_player_id"],
        row["bowler_player_id"],
        row["batsman_runs"],
        row["extras"],
        row["total_runs"],
        row["extrastype"],
    )
    # print(deliveries_tuple)

    cursor.execute("""
        INSERT INTO deliveries (
        match_id,
        inning,
        over_no,
        ball_no,
        batting_team_id,
        bowling_team_id,
        striker_player_id,
        non_striker_player_id,
        bowler_player_id,
        batsman_runs,
        extras,
        total_runs,
        extrastype
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        
    """,deliveries_tuple)

connection.commit()



print(deliveries_data.head())