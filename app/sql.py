# Lawson Hale
# Assignment 5

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import Column, Integer, SmallInteger, String, Numeric, create_engine, select
import pymysql
import csi3335 as cfg

import sys

class Base(DeclarativeBase):
    pass

class Franchises(Base):
    __tablename__ = "franchises" # required

    franchID = Column(String(3), primary_key=True) # required
    franchName = Column(String(50))
    active = Column(String(1))
    NAassoc = Column(String(3))

class Teams(Base):
    __tablename__ = "teams" # required

    teams_ID = Column(Integer, primary_key=True) # required
    teamID = Column(String(3))
    yearid = Column(SmallInteger)
    lgID = Column(String(2))
    divID = Column(String(1))
    franchID = Column(String(3))
    team_name = Column(String(50))
    team_rank = Column(SmallInteger)
    team_G = Column(SmallInteger)
    team_G_home = Column(SmallInteger)
    team_W = Column(SmallInteger)
    team_L = Column(SmallInteger)
    DivWin = Column(String(1))
    WCWin = Column(String(1))
    LgWin = Column(String(1))
    WSWin = Column(String(1))
    team_R = Column(SmallInteger)
    team_AB = Column(SmallInteger)
    team_H = Column(SmallInteger)
    team_2B = Column(SmallInteger)
    team_3B = Column(SmallInteger)
    team_HR = Column(SmallInteger)
    team_BB = Column(SmallInteger)
    team_SO = Column(SmallInteger)
    team_SB = Column(SmallInteger)
    team_CS = Column(SmallInteger)
    team_HBP = Column(SmallInteger)
    team_SF = Column(SmallInteger)
    team_RA = Column(SmallInteger)
    team_ER = Column(SmallInteger)
    team_ERA = Column(Numeric)
    team_CG = Column(SmallInteger)
    team_SHO = Column(SmallInteger)
    team_SV = Column(SmallInteger)
    team_IPouts = Column(Integer)
    team_HA = Column(SmallInteger)
    team_HRA = Column(SmallInteger)
    team_BBA = Column(SmallInteger)
    team_SOA = Column(SmallInteger)
    team_E = Column(SmallInteger)
    team_DP = Column(SmallInteger)
    team_FP = Column(Numeric)
    park_name = Column(String(50))
    team_attendance = Column(Integer)
    team_BPF = Column(SmallInteger)
    team_PPF = Column(SmallInteger)
    team_projW = Column(SmallInteger)
    team_projL = Column(SmallInteger)

# Connect to database
enginestr = "mysql+pymysql://" +cfg.mysql['user']+":" +cfg.mysql['password']+"@"\
+cfg.mysql['host']+":3306/" +cfg.mysql['db']

engine = create_engine(enginestr)

Session = sessionmaker(bind=engine)
session = Session()

# Create a statement to join all active franchises with their respective 
# teams from 2025
stmt = (
    select(Teams)
    .join(Franchises, Teams.franchID == Franchises.franchID)
    .where(Franchises.active == 'Y')
    .where(Teams.yearid == 2025)
)

# Get the results
franches = session.scalars(stmt).all() 

# loop through the results and add a new team for 2026 with gotten information
for franch in franches:
    # add necessary information, omit unnecessary information
    new_team = Teams(
        teamID=franch.teamID,
        lgID=franch.lgID,
        divID=franch.divID,
        franchID=franch.franchID,
        team_name=franch.team_name,
        yearid=2026,
    )
    session.add(new_team)
    # print to verify information is correct
    # print(new_team.teamID, new_team.lgID, new_team.divID, new_team.franchID, new_team.team_name, new_team.team_projW)
    
# rollback or commit as desired
session.rollback()
# session.commit()
