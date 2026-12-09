from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from decimal import Decimal, ROUND_HALF_UP
from typing import List
app=FastAPI(title="TripSphere Pricing & Discovery Engine",version="1.0.0")
class PriceRequest(BaseModel): nightly_rate:Decimal=Field(gt=0); nights:int=Field(ge=1,le=365); occupancy:int=Field(ge=1,le=12); seasonal_multiplier:Decimal=Field(default=Decimal("1"),ge=Decimal("0.5"),le=Decimal("3")); discount_percent:Decimal=Field(default=Decimal("0"),ge=0,le=80); tax_percent:Decimal=Field(default=Decimal("12"),ge=0,le=40)
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/price/quote")
def quote(x:PriceRequest):
    subtotal=x.nightly_rate*x.nights*x.seasonal_multiplier
    occupancy_factor=Decimal("1")+max(0,x.occupancy-2)*Decimal("0.05")
    gross=subtotal*occupancy_factor; discount=gross*x.discount_percent/100; taxable=gross-discount; tax=taxable*x.tax_percent/100
    money=lambda n:n.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
    return {"currency":"INR","nights":x.nights,"base":str(money(subtotal)),"occupancy_adjustment":str(money(gross-subtotal)),"discount":str(money(discount)),"tax":str(money(tax)),"total":str(money(taxable+tax)),"assumptions":"Occupancy adds 5% per guest above two; tax and seasonal multipliers are configurable demo rules."}
class Candidate(BaseModel): id:str; name:str; city:str; rating:float=Field(ge=0,le=5); nightly_rate:float=Field(gt=0)
class SearchRequest(BaseModel): city:str; budget:float=Field(gt=0); guests:int=Field(ge=1,le=12); properties:List[Candidate]
@app.post("/search/rank")
def rank(x:SearchRequest):
    matches=[p for p in x.properties if p.city.lower()==x.city.lower() and p.nightly_rate<=x.budget]
    return {"data":sorted(matches,key=lambda p:(-p.rating,p.nightly_rate)),"ranking":"Rating descending, then nightly price ascending","count":len(matches)}
