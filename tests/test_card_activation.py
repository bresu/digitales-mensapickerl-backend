import pytest
from app.services.activation import validate_UID_format
from app.models.staff import Staff
from app.models.card_activation import CardActivation

VALID_UID = "aa:bb:cc:dd:ee:ff:01"

def seed_staff(db_session, staff_id="staff-1", location="FV JUS"):
    s = Staff(id=staff_id, location=location)
    db_session.add(s)
    db_session.commit()
    return s

def seed_activation(db_session, uid=VALID_UID, staff_id="staff-1"):
    a = CardActivation(uid=uid, staff_id=staff_id, location="unknown")
    db_session.add(a)
    db_session.commit()
    return a

def test_invalid_UID_format(client, db_session):
    seed_staff(db_session, staff_id="staff-1")

    r = client.post("/activate", json={"UID": "invalid_UID", "staff_id": "staff-1"})
    assert r.status_code == 400
    assert r.json()["detail"] == "Invalid UID format"

def test_valid_UID_format():
    assert validate_UID_format("aa:bb:cc:dd:ee:ff:01") is True

def test_invalid_staff_credentials(client, db_session):
    # no staff seeded => unauthorized
    r = client.post("/activate", json={"UID": VALID_UID, "staff_id": "not-staff"})
    assert r.status_code == 403
    assert r.json()["detail"] == "Unauthorized"

def test_UID_already_exists(client, db_session):
    seed_staff(db_session, staff_id="staff-1")
    seed_activation(db_session, uid=VALID_UID, staff_id="staff-1")

    r = client.post("/activate", json={"UID": VALID_UID, "staff_id": "staff-1"})
    assert r.status_code == 409
    assert r.json()["detail"] == "UID already exists"

def test_valid_staff_credentials_creates_entry(client, db_session):
    seed_staff(db_session, staff_id="staff-1")

    uid2 = "aa:bb:cc:dd:ee:ff:02"
    r = client.post("/activate", json={"UID": uid2, "staff_id": "staff-1"})
    assert r.status_code == 200
    body = r.json()
    assert body["message"] == "Card activated successfully"
    assert body["activation"]["uid"] == uid2
    assert body["activation"]["staff_id"] == "staff-1"