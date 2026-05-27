from flask import Flask 
import mysql.connector

app=Flask(__name__)

def grt_db_connection():
    return mysql.connector,connect(host='db',user='root',password='root',database='testdb')

@app.route("/")
def home():
    conn=get_db_connection()
    cursor=conn.cursor()
    cursor.execute("select 'Hello from MYSql!'")
    result=cursor.fetchone()
    conn.close()
    return result[0]

if __name__=="__main__"
    app.run(host='0.0.0.0',port=5000)