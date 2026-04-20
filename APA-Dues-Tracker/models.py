# models.py

from sqlalchemy import CheckConstraint
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.mysql import ENUM
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

#region Division
class Division(db.Model):
    __tablename__ = 'divisions'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    # Relationship to Teams
    teams = db.relationship('Team', back_populates='division', cascade='all, delete-orphan')
#endregion

#region Team
class Team(db.Model):
    __tablename__ = 'teams'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    # Relationship to Division
    division = db.relationship('Division', back_populates='teams')
#endregion

#region Year
class Year(db.Model):
    __tablename__ = 'years'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region Session
class Session(db.Model):
    __tablename__ = 'sessions'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region SessionDivision
class SessionDivision(db.Model):
    __tablename__ = 'session_divisions'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    # Relationships
    session = db.relationship('Session', backref='session_divisions', cascade='all, delete')
    division = db.relationship('Division', backref='session_divisions', cascade='all, delete')
#endregion

#region SessionTeam
class SessionTeam(db.Model):
    __tablename__ = 'session_teams'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region Week
class Week(db.Model):
    __tablename__ = 'weeks'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region DuesRecord
class DuesRecord(db.Model):
    __tablename__ = 'dues_records'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region Users
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion
