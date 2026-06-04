from database import Expenssive, Company
from peewee import fn
from datetime import *


def create_expenssive(company_id: int, name: str, price: int, category:str, date:str, day: int):
    Expenssive.create(company=company_id, name=name, price=price, category=category, date=date, day=day)

def get_all_expenssives(company_id: int):
    return Expenssive.select().where(Expenssive.company == company_id)

def get_expenssive_by_name(name: str):
    return Expenssive.select().where(Expenssive.name == name).get()

def get_all_categories(company_id: int):
    return Expenssive.select(Expenssive.category).distinct().where(Expenssive.company == company_id).order_by(Expenssive.category)

def get_expenssive_from_category(company_id: int, category: str):
    return Expenssive.select().where((Expenssive.category == category) & (Expenssive.company == company_id))

def add_company(name: str, password: str):
    Company.create(name=name, password=password)

def company_exists(name: str) -> bool:
    return Company.select().where(Company.name == name).exists()

def get_company_by_name(name: str):
    return Company.get_or_none(Company.name == name)

def prices_of_first_week(company_id: int):
    return Expenssive.select(fn.SUM(Expenssive.price)).where((Expenssive.day <= 7) & (Expenssive.company == company_id)).scalar()

def prices_of_second_week(company_id: int):
    return Expenssive.select(fn.SUM(Expenssive.price)).where((Expenssive.day.between(8, 14)) & (Expenssive.company == company_id)).scalar()

def prices_of_third_week(company_id: int):
    return Expenssive.select(fn.SUM(Expenssive.price)).where((Expenssive.day.between(15, 21)) & (Expenssive.company == company_id)).scalar()

def prices_of_fourth_week(company_id: int):
    return Expenssive.select(fn.SUM(Expenssive.price)).where((Expenssive.day.between(22, 28)) & (Expenssive.company == company_id)).scalar()

def prices_of_last_days(company_id: int):
    return Expenssive.select(fn.SUM(Expenssive.price)).where((Expenssive.day.between(29, 31)) & (Expenssive.company == company_id)).scalar()

def delete_expenssive(expenssive_id: int):
    Expenssive.delete().where(Expenssive.id == expenssive_id).execute()

def restore_user_password(name: str, user_password: str):
    Company.update(password=user_password).where(Company.name == name).execute()