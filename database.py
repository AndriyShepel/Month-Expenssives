from peewee import *


db = SqliteDatabase('db.sqlite')

class Company(Model):
    name = TextField()
    password = TextField()
    
    class Meta():
        database = db

class Expenssive(Model):
    name = TextField()
    price = IntegerField()
    category = TextField()
    date = DateField()
    day = IntegerField()
    company = ForeignKeyField(Company, backref='expenssive')

    class Meta():
        database = db
        
def init_db():
    db.connect()
    # db.drop_tables([Company, Expenssive])
    db.create_tables([Company, Expenssive])