import mysql.connector
import pandas as pd
print(mysql.connector.__version__)

connection = mysql.connector.connect(
    host="localhost", # where is the sql server preset (server ka address) localhost means same system mai hai
    user="root",
    password = "Pav@0211",
    database="ipl_analysis"
)
cursor = connection.cursor()

# inserting the data into teams table using the python

teams_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\teams.csv")


# for _, row in teams_data.iterrows():
#     cursor.execute("INSERT INTO teams (team_name) VALUES(%s)", (row["team_name"],))
#
# connection.commit()


players_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\players.csv")

# for _, row in players_data.iterrows():
#     cursor.execute("INSERT INTO players(player_name) values (%s)", (row['player_name'],))
#
# connection.commit()


matches_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\matches.csv")

for _, row in matches_data.iterrows():
    row = row.where(pd.notnull(row), None)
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
    """, tuple(row),)

connection.commit()

# print(cursor)
# print(teams_data)












