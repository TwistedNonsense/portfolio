# dashboard_routes.py

import json
from datetime import date, datetime

from flask import Blueprint, current_app, flash, make_response, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required
from sqlalchemy.orm import joinedload

from extensions import db
from models import (
    Event,
    League,
    NewsChangelogEntry,
    NewsRoadmapItem,
    Role,
    Season,
    Team,
    User,
    Venue,
    Wrestler,
    t_EventsTeams,
)
from utils.logging_helpers import log_critical, log_error, log_info, log_warning, log_user

dashboard_bp = Blueprint('dashboard', __name__)

MAX_CALENDAR_EVENTS = 200

#region Main Dashboard
@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
    log_info("%s accessed the dashboard", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion Main Dashboard

#region Dashboard Events List Partial (AJAX)
@dashboard_bp.route('/dashboard/events_list')
@login_required
def dashboard_events_list():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion Dashboard Events List Partial (AJAX)

#region Create News Item
@dashboard_bp.route('/dashboard/news/roadmap', methods=['POST'])
@login_required
def create_news_roadmap_item():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion create news item

#region Delete News Item
@dashboard_bp.route('/dashboard/news/roadmap/<int:item_id>/delete', methods=['POST'])
@login_required
def delete_news_roadmap_item(item_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion delete news item

# ==========================
# Dashboard Helper Functions
# ==========================
#region get_upcoming_events
def get_upcoming_events(user, team, view='upcoming', page=1, per_page=5):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion get_upcoming_events
#region get_calendar_events
def get_calendar_events(user, team):
    if user.has_role('super_admin'):
        # Super Admin sees all events
        return (
            Event.query
            .order_by(Event.event_date.asc(), Event.event_id.asc())
            .limit(MAX_CALENDAR_EVENTS)
            .all()
        )
    elif user.has_role('league_admin') and user.user_league:
        return (
            Event.query.join(Event.event_season)
            .filter(Event.event_season.has(Season.season_league_id == user.user_league.league_id))
            .order_by(Event.event_date.asc(), Event.event_id.asc())
            .limit(MAX_CALENDAR_EVENTS)
            .all()
        )
    elif team:
        return (
            Event.query.join(
                t_EventsTeams, t_EventsTeams.c.event_id == Event.event_id
            )
            .filter(t_EventsTeams.c.team_id == team.team_id)
            .order_by(Event.event_date.asc(), Event.event_id.asc())
            .limit(MAX_CALENDAR_EVENTS)
            .all()
        )
    return []
#endregion get_calendar_events
#region get_roster_stats
def get_roster_stats(user, team):
    if user.has_role('coach') and team:
        wrestler_counts = (
            db.session.query(
                Wrestler.wrestler_group,
                db.func.count(Wrestler.wrestler_id)
            )
            .filter_by(wrestler_team_id=team.team_id)
            .group_by(Wrestler.wrestler_group)
            .all()
        )
        return {group: count for group, count in wrestler_counts}
    return None
#endregion get_roster_stats
