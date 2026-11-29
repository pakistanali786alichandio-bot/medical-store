from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime
import uuid

app = FastAPI(title="Pharmacy Billing API")

# React frontend (Vite/CRA) ko connect karne ke liye CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production mein specific frontend URL dein
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TAX_RATE = 0.14  # 14% tax


class Medicine(BaseModel):
    id: int
    name: str
    category: str
    price: float
    stock: int


class CartItemInput(BaseModel):
    id: int
    name: str
    price: float
    qty: int = Field(gt=0)


class CheckoutRequest(BaseModel):
    customer_name: str = Field(min_length=1)
    items: List[CartItemInput] = Field(min_length=1)


# Sample Pharmacy Inventory
MEDICINES: List[Medicine] = [
    Medicine(id=1, name="Panadol 500mg Strip", category="Analgesic", price=120.0, stock=50),
    Medicine(id=2, name="Augmentin 625mg", category="Antibiotic", price=850.0, stock=25),
    Medicine(id=3, name="Brufen Syrup 120ml", category="Antipyretic", price=190.0, stock=30),
    Medicine(id=4, name="Risek 20mg Capsule", category="PPI / Gastric", price=420.0, stock=40),
    Medicine(id=5, name="Cetirizine 10mg", category="Antihistamine", price=95.0, stock=60),
    Medicine(id=6, name="qrs Sachet Pack", category="Hydration", price=60.0, stock=100),
     Medicine(id=19, name=" Sachet Pack", category="Hydration", price=60.0, stock=100),
    
]

ORDERS: List[dict] = []


@app.get("/")
def root():
    return {"status": "ok", "message": "Pharmacy backend is running", "tax_rate": TAX_RATE}


@app.get("/api/medicines", response_model=List[Medicine])
def get_medicines(search: str = ""):
    query = search.strip().lower()
    if not query:
        return MEDICINES
    return [
        med for med in MEDICINES
        if query in med.name.lower() or query in med.category.lower()
    ]


@app.post("/api/checkout")
def create_order(payload: CheckoutRequest):
    subtotal = 0.0
    processed_items = []

    for item in payload.items:
        med = next((m for m in MEDICINES if m.id == item.id), None)
        if not med:
            raise HTTPException(status_code=404, detail=f"Medicine ID {item.id} not found")
        if med.stock < item.qty:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {med.name}. Available: {med.stock}",
            )

        line_total = round(med.price * item.qty, 2)
        subtotal += line_total
        med.stock -= item.qty

        processed_items.append({
            "id": med.id,
            "name": med.name,
            "unit_price": med.price,
            "qty": item.qty,
            "line_total": line_total,
        })

    subtotal = round(subtotal, 2)
    tax_amount = round(subtotal * TAX_RATE, 2)
    grand_total = round(subtotal + tax_amount, 2)

    order = {
        "order_id": f"ORD-{str(uuid.uuid4())[:8].upper()}",
        "customer_name": payload.customer_name.strip(),
        "items": processed_items,
        "subtotal": subtotal,
        "tax_percent": 14,
        "tax_amount": tax_amount,
        "grand_total": grand_total,
        "created_at": datetime.now().isoformat(),
    }
    ORDERS.append(order)
    return {"message": "Bill generated successfully", "order": order}


@app.get("/api/orders")
def list_orders():
    return ORDERS