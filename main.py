from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, Session
from datetime import datetime

DATABASE_URL = "sqlite:///./inventory.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

app = FastAPI()

# MODELOS

class Fabric(Base):
    __tablename__ = "fabrics"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    quantity = Column(Float)
    unit_cost = Column(Float)
    supplier = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Supply(Base):
    __tablename__ = "supplies"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    category = Column(String)
    stock = Column(Float)
    cost = Column(Float)


class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    phone = Column(String)
    address = Column(String)
    email = Column(String)


Base.metadata.create_all(bind=engine)

# DB SESSION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# FABRICS
@app.post("/fabrics/")
def create_fabric(data: dict, db: Session = Depends(get_db)):
    fabric = Fabric(**data)
    db.add(fabric)
    db.commit()
    db.refresh(fabric)
    return fabric


@app.get("/fabrics/")
def get_fabrics(db: Session = Depends(get_db)):
    return db.query(Fabric).all()


# SUPPLIES
@app.post("/supplies/")
def create_supply(data: dict, db: Session = Depends(get_db)):
    supply = Supply(**data)
    db.add(supply)
    db.commit()
    return supply


@app.get("/supplies/")
def get_supplies(db: Session = Depends(get_db)):
    return db.query(Supply).all()


# CLIENTS
@app.post("/clients/")
def create_client(data: dict, db: Session = Depends(get_db)):
    client = Client(**data)
    db.add(client)
    db.commit()
    return client


@app.get("/clients/")
def get_clients(db: Session = Depends(get_db)):
    return db.query(Client).all()