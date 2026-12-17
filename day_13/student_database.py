from sqlalchemy import create_engine,MetaData,Table,Column,String,Integer

engine = create_engine("sqlite:///std_database.db", echo = True)

metadata = MetaData()

std_table = Table(
    "student_table",
    metadata,
    Column("std_id" , Integer,primary_key = True),
    Column("std_name" , String(150) , unique = True , nullable = False),
    Column("std_mobile_no" , Integer , unique = True , nullable = False),
    Column("std_email" , String(200), unique = True , nullable = False),
    Column("std_password" , String(100), unique = True , nullable = False),
    Column("std_confirm_p", String(100),nullable = False)
)

metadata.create_all(bind = engine)