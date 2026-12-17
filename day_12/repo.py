from main import user,engine
from sqlalchemy import insert,select,update,delete

def insert_(name,email):
    stmt = insert(user).values(name = name , email = email)
    with engine.begin() as connection:
        connection.execute(stmt)
        print("executed !")
    print(stmt)

def read_all():
    stmt = select(user)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        rows = data.fetchall()
        for row in rows:
            print(f"user_id :{row[0]} user_name:{row[1]} user_email:{row[2]}")


def read_one(user_id):
    stmt = select(user).where(user.c.id == user_id)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        rows = data.fetchone()
        if rows:
            print(f"user_id :{rows[0]} user_name:{rows[1]} user_email:{rows[2]}")
        else:
            print(f"user_id is not found {user_id}")

def update_(users_id,email):
    stmt = update(user).where(user.c.id == users_id).values(email = email)
    with engine.begin() as connection:
        connection.execute(stmt)
        print("executed")

def delete_(user_id):
    stmt = delete(user).where(user.c.id == user_id)
    with engine.begin() as connection:
        data = connection.execute(stmt)
        print(f"deleted {user_id} successfuly")



# insert_("shivareddy","reddy@gmail.com")
# read_all()
# read_one(1)
# read_one(3)
# update_(1,"shivareddy@gmail.com")
delete_(2)