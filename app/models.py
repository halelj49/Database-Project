import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import Column, Integer, String, Numeric, SmallInteger, \
    create_engine, text
# from app import app
import pymysql
import app.csi3335f2026 as cfg

import sys

class Base(DeclarativeBase):
    pass

# information for seriespost table
class SeriesPost(Base):
    __tablename__ = "seriespost"
    seriespost_ID = Column(Integer,primary_key=True)
    teamIDwinner = Column(String(3))
    teamIDloser = Column(String(3))
    yearID = Column(SmallInteger)
    round = Column(String(5))
    wins = Column(SmallInteger)
    losses = Column(SmallInteger)
    ties =Column(SmallInteger)

# minimal required information from teams table
class Teams(Base):
    __tablename__ = "teams"
    teams_ID = Column(Integer,primary_key=True)
    teamID = Column(String(3))
    yearID = Column(SmallInteger)
    team_name = Column(String(50))

# returns all playoff teams from 2025
def getPlayoffTeams():

    # con = pymysql.connect(host=cfg.mysql['host'],user=cfg.mysql['user'],password=cfg.mysql['password'],database=cfg.mysql['database'])

    try:
        enginestr = "mysql+pymysql://" \
        "{user}:{password}@{host}:3306/{database}".format(
            user=cfg.mysql['user'],
            password=cfg.mysql['password'],
            host=cfg.mysql['host'],
            database=cfg.mysql['database']
        )
        engine = create_engine(enginestr)
        with engine.connect() as conn:
            # cur = con.cursor()

            sql = '''select seriespost.yearid, t1.team_name, wins, losses, t2.team_name  
            from seriespost join teams t1 on (t1.teamid = seriespost.teamIDwinner and t1.yearid = seriespost.yearid)
            join teams t2 on (t2.teamid = seriespost.teamIDloser and t2.yearid = seriespost.yearid)
            where seriespost.yearid = 2025'''
            result = conn.execute(text(sql))


            teams = result.fetchall()
            return teams

    except Exception:
        conn.rollback()
        print("Database exception.")
        raise
    else:

        conn.commit()
    finally:
        conn.close()

