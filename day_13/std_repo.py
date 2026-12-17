from student_database import std_table,engine
from sqlalchemy import insert,select

def inserting(id , name,phone_no,email,password,conf_pw):
    stmt = insert(std_table).values(std_id = id, std_name = name ,std_mobile_no = phone_no,std_email = email, std_password = password , std_confirm_p = conf_pw)
    with engine.begin() as conn:
        conn.execute(stmt)
        print("executed")

def getting_datas():
    stmt = select(std_table)
    with engine.begin() as conn:
        data = conn.execute(stmt)
        rows = data.fetchall()
        return [dict(row._mapping) for row in rows]
