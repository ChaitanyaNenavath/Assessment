import sqlite3

conn = sqlite3.connect("calls.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO calls
(mc_number,load_id,outcome,sentiment,final_rate)
VALUES
('123456','LD001','BOOKED','POSITIVE',1850)
""")

cursor.execute("""
INSERT INTO calls
(mc_number,load_id,outcome,sentiment,final_rate)
VALUES
('654321','LD002','NEGOTIATION_FAILED','NEGATIVE',0)
""")

cursor.execute("""
INSERT INTO calls
(mc_number,load_id,outcome,sentiment,final_rate)
VALUES
('789101','LD001','BOOKED','NEUTRAL',1900)
""")

conn.commit()

print("Data Inserted")