from sqlalchemy import create_engine,Table,Column,MetaData,String,Integer

engine = create_engine("sqlite:///demo.db",echo = True)

metadata = MetaData()

user = Table(
    "user_Table" , 
    metadata, 
    Column("id" , Integer,primary_key = True),
    Column("name" , String(150), nullable = False),
    Column("email" , String(150), unique = True , nullable = False)
)

metadata.create_all(bind = engine)
