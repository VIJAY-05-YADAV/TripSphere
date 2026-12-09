from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_quote():
 r=client.post('/price/quote',json={'nightly_rate':'1000','nights':2,'occupancy':2});assert r.status_code==200;assert r.json()['total']=='2240.00'
def test_invalid_nights():
 r=client.post('/price/quote',json={'nightly_rate':'1000','nights':0,'occupancy':2});assert r.status_code==422
def test_rank():
 r=client.post('/search/rank',json={'city':'Goa','budget':5000,'guests':2,'properties':[{'id':'1','name':'A','city':'Goa','rating':4.8,'nightly_rate':4500}]});assert r.json()['count']==1
