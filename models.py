from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
import datetime

Base = declarative_base()

class CRMLead(Base):
    __tablename__ = "crm_leads"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    stage = Column(String, default="Potential")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Warranty(Base):
    __tablename__ = "warranty"
    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    tap_serial = Column(String)
    boiler_serial = Column(String)
    chiller_serial = Column(String)
    status = Column(String, default="Pending Review")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
