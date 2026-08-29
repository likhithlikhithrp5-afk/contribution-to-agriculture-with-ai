import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.database.connection import Base

from backend.app.database.repository import (
    create_user,
    create_farm,
    add_soil_data,
    add_yield_record,
    get_farm_history
)


TEST_DATABASE_URL = "sqlite:///:memory:"


@pytest.fixture
def db_session():

    engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={
            "check_same_thread": False
        }
    )

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    session = TestingSessionLocal()

    try:
        yield session

    finally:
        session.close()


def test_database_crud(db_session):

    # Create user
    user = create_user(
        db_session,
        full_name="Rajesh Kumar",
        email="rajesh@example.com"
    )

    assert user.id is not None
    assert user.full_name == "Rajesh Kumar"


    # Create farm
    farm = create_farm(
        db_session,
        user_id=user.id,
        name="Green Valley Farm",
        location="Punjab",
        area_hectares=5.0
    )

    assert farm.id is not None
    assert farm.user_id == user.id


    # Add soil data
    soil = add_soil_data(
        db_session,
        farm_id=farm.id,
        nitrogen=45.0,
        phosphorus=30.0,
        potassium=20.0,
        ph_level=6.5
    )

    assert soil.id is not None
    assert soil.ph_level == 6.5


    # Add yield record
    yield_record = add_yield_record(
        db_session,
        farm_id=farm.id,
        crop_name="Wheat",
        season_name="Rabi",
        year=2024,
        rainfall_mm=120.0,
        temperature_c=22.5,
        fertilizer_kg=150.0,
        yield_tons_per_hectare=3.8
    )

    assert yield_record.id is not None

    assert (
        yield_record.yield_tons_per_hectare
        == 3.8
    )


    # Get farm history
    history = get_farm_history(
        db_session,
        farm_id=farm.id
    )

    assert history["farm_name"] == "Green Valley Farm"

    assert len(
        history["yield_history"]
    ) == 1

    assert (
        history["yield_history"][0]["crop"]
        == "Wheat"
    )