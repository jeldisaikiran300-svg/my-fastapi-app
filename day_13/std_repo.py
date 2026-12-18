from student_database import std_table,engine
from sqlalchemy import insert,select,update,delete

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

def getting_data_one(id):
    stmt = select(std_table).where(std_table.c.std_id == id)
    with engine.begin() as conn:
        data = conn.execute(stmt)
        row = data.fetchone()
        if row:
            return dict(row._mapping)
        else:
            return None    

def updating(std_id,name,phone_no,email,password):
    stmt = update(std_table).where(std_table.c.std_id == std_id).values(std_name = name,std_mobile_no = phone_no , std_email = email , std_password = password)
    with engine.begin() as conn:
        data = conn.execute(stmt)
        return data.rowcount > 0


def deleting(std_id):
    stmt = delete(std_table).where(std_table.c.std_id == std_id)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        return data.rowcount > 0

