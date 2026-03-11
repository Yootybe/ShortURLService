from typing import Any
import pytest
from fastapi import HTTPException
from app.main import get_stats

from app.utils import generate_short_id

def test_generate_short_id_length():
    short_id = generate_short_id()
    assert len(short_id) == 6

def test_generate_short_id_random():
    id1 = generate_short_id()
    id2 = generate_short_id()
    assert id1 != id2

class FakeDBSession:
    def query(self, model):
        return self
    def filter(self, condition):
        return self
    def first(self):
        return None

def test_get_stats_not_found():
    fake_db: Any = FakeDBSession()
    with pytest.raises(HTTPException) as exc_info:
        get_stats("nonexistent", db=fake_db)
    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Link not found"