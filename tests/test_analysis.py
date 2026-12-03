import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.analysis import compare
client=TestClient(app)

def test_match():
    r=compare('Python Docker','Python Docker Kubernetes')
    assert 0 < r['score'] < 100 and r['missing']==['kubernetes']
def test_aliases():
    assert compare('JS Postgres','JavaScript PostgreSQL')['score']==100
def test_repetition_does_not_inflate_resume():
    assert compare('Python '*50,'Python Docker')['score']==compare('Python','Python Docker')['score']
def test_empty():
    with pytest.raises(ValueError): compare('the and','Python')
def test_endpoint():
    assert client.post('/api/analyze',json={'cv':'Python and SQL','job':'Python and SQL'}).json()['score']==100
def test_validation():
    assert client.post('/api/analyze',json={'cv':'','job':'Python and SQL'}).status_code==422
def test_bad_pdf():
    assert client.post('/api/analyze/pdf',data={'job':'Python developer'},files={'file':('bad.pdf',b'bad','application/pdf')}).status_code==415

def test_readable_pdf():
    from pathlib import Path
    fixture=Path(__file__).parent/'fixtures'/'sample_resume.pdf'
    r=client.post('/api/analyze/pdf',data={'job':'Python SQL Docker'},files={'file':('resume.pdf',fixture.read_bytes(),'application/pdf')})
    assert r.status_code==200 and r.json()['matched_terms']==3


def test_turkish_case_and_stopwords():
    r = client.post("/api/analyze", json={"cv": "İŞLETİM ve GÜVENLİK", "job": "işletim ile güvenlik", "language": "tr"})
    assert r.json()["score"] == 100
