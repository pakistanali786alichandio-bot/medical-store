# FastAPI aur Pydantic ki required classes import kar rahe hain.
from fastapi import FastAPI
from pydantic import BaseModel


# FastAPI application create kar rahe hain.
app = FastAPI(
    title="Expense Tracker API",
    description="Personal Expense Management System",
    version="1.0.0"
)


# Expense ka data structure define kar rahe hain.
# BaseModel Pydantic ki class hai jo incoming data validate karti hai.
class Expense(BaseModel):

    # Har field ke baad : laga kar uska data type define hota hai.
    title: str       # Expense ka naam, example: Lunch
    amount: float    # Expense ki amount, example: 500.50
    category: str    # Expense ki category, example: Food


# Empty list jahan expenses temporarily store honge.
# [] Python ki list hai.
expenses = []


# Home API: GET request par welcome message return hoga.
@app.get("/")
def home():

    # {} Python dictionary hai.
    # return response user ko wapas bhejta hai.
    return {
        "message": "Welcome to Expense Tracker API",
        "status": "Running"
    }


# GET method: Tamam expenses hasil karne ke liye.
@app.get("/expenses")
def get_expenses():

    # expenses list ka current data return hoga.
    return expenses


# POST method: Naya expense add karne ke liye.
# "/expenses" API ka URL path hai.
# status_code=201 ka matlab successful creation.
@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):

    # expense: Expense ka matlab:
    # Request body ka data Expense model ke mutabiq validate hoga.
    # expense.title se user ka diya hua title access karte hain.

    # Naya expense dictionary create kar rahe hain.
    new_expense = {
        "id": len(expenses) + 1,  # Har naye expense ko ID dena.
        "title": expense.title,   # Expense ka naam lena.
        "amount": expense.amount, # Expense ki amount lena.
        "category": expense.category  # Expense ki category lena.
    }

    # append() Python list ka method hai.
    # Ye new_expense ko expenses list ke end mein add karta hai.
    expenses.append(new_expense)

    # Naya expense response mein return kar rahe hain.
    return new_expense