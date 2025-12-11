import mysql.connector
import numpy as np
import pandas as pd


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Pav@0211",
    database="ipl_analysis"
)

cursor = connection.cursor()

cursor.execute("select delivery_id, match_id, inning, over_no, ball_no from deliveries ")

# delivery map is used for mapping the delivery_id in the wickets table
delivery_map = {
    (match_id, inning, over_no, ball_no) : delivery_id for (delivery_id,match_id, inning, over_no, ball_no) in cursor.fetchall()
}


wickets_data = pd.read_csv("D:\\01_AF\\DANLC_COURSE\\FinalProject\\Ipl_analysis_python\\wicket.csv")

#replace the null values with none
wickets_data = wickets_data.replace({np.nan: None})


# print(wickets_data)


# removing the empty records and keeping only the wicket happened records
wickets_data = wickets_data.dropna(subset=["dismissed_type"])
# print(wickets_data)


for index, row in wickets_data.iterrows():
    key = (
        row["match_id"],
        row["inning"],
        row["over_no"],
        row["ball_no"],
    )
    delivery_id = delivery_map.get(key)


    wicket_tuple = (
        row["match_id"],
        delivery_id,
        row["dismissed_player_id"],
        row["dismissed_bowler_id"],
        row["fielder_player_id"],
        row["dismissed_type"]
    )
    cursor.execute("""
        INSERT INTO wicket (
        match_id,
        delivery_id,
        dismissed_player_id,
        dismissed_bowler_id,
        fielder_player_id,
        dismissed_type
        ) values (%s, %s, %s, %s, %s, %s)
    """, wicket_tuple )

connection.commit()



cursor.execute("select * from wicket")
data = cursor.fetchall()
data_df = pd.DataFrame(data)
data_df.to_csv("test_wicket.csv", index=False)

print(data)

