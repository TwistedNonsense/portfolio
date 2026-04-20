# events_routes.py

import csv
import os, shutil
from decimal import Decimal
from datetime import date, datetime
from io import StringIO

from flask import Blueprint, current_app, flash, jsonify, make_response, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required
from sqlalchemy import and_, or_
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import aliased
from sqlalchemy.sql import func

from extensions import db
from models import Bout, Event, League, LeagueAdmins, MatchupParameters, Permissions, WeightClass, t_EventRoster, t_EventsTeams, Team, User, Venue, Wrestler
from routes.auth_routes import access_denied
from routes.madison_routes import create_bouts, detect_bout_sheets_folder
from utils.league_id import get_user_league_id, get_event_host_league, is_host_event_admin_for_event
from utils.logging_helpers import log_critical, log_error, log_info, log_warning, log_user
from utils.rbac import permission_required, role_required  

events_bp = Blueprint('events', __name__)

DEFAULT_EVENTS_LIST_PER_PAGE = 25
MAX_EVENTS_LIST_PER_PAGE = 100

#region Display all events
@events_bp.route('/events')
@login_required
@permission_required('event_view_all') 
def events():
    log_info("%s viewed the events list page", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion display all events

#region Search Events
@events_bp.route('/events/search', methods=['GET', 'POST'])
@login_required
@permission_required('event_view_all')
def events_search():
    log_info("%s accessed the event search page", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion search events

#region Display individual event
@events_bp.route('/event/<int:event_id>')
@login_required
@permission_required('event_view')
def event_details(event_id):
    log_info("%s viewed details for event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion display individual event

#region Event Edit
@events_bp.route('/event/edit/<int:event_id>', methods=['GET', 'POST'])
@login_required
@permission_required('event_edit')
def event_edit(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion event edit

#region Create Event
@events_bp.route('/event/create', methods=['GET', 'POST'])
@login_required
@permission_required('event_create')
def event_create():
    log_info("%s attempted to create a new event", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion create event

#region Add Team to Event
@events_bp.route('/event/<int:event_id>/add_team', methods=['POST'])
@login_required
@permission_required('event_edit')
def add_team_to_event(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion add team to event

#region Remove Team from Event
@events_bp.route('/event/<int:event_id>/remove_team', methods=['POST'])
@login_required
@permission_required('event_edit')
def remove_team_from_event(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion remove team from event

#region Matchup Prep
@events_bp.route('/matchup-prep/<int:event_id>')
@login_required
@permission_required('event_edit')
def render_matchup_prep(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion matchup prep

#region Event Attendance
@events_bp.route('/event_attendance/<int:event_id>')
@login_required
@permission_required('roster_view_subset')
def view_event_attendance(event_id):
    log_info("%s viewed attendance for event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion event attendance

#region Event Admin wrestler update (limited fields)
@events_bp.route('/<int:event_id>/event_admin_update_wrestler', methods=['POST'])
@login_required
@permission_required('event_edit')
def event_admin_update_wrestler(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion

#region Lock Event
@events_bp.route('/lock_event/<int:event_id>', methods=['POST'])
@login_required
@permission_required('event_edit')
def lock_event(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion lock event

#region Unlock Event
@events_bp.route('/unlock_event/<int:event_id>', methods=['POST'])
@login_required
@permission_required('event_edit')
def unlock_event(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion unlock event

#region End Event
@events_bp.route('/end_event/<int:event_id>', methods=['POST'])
@login_required
@permission_required('event_edit')
def end_event(event_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion end event

#region Delete Event
@events_bp.route('/event/delete/<int:event_id>', methods=['POST'])
@login_required
@permission_required('event_delete')
def event_delete(event_id):
    """Permanently delete an event and its related data.

    This removes bouts, roster entries, event-team associations, matchup parameters,
    external wrestlers created for this event, and any temporary files, then deletes
    the Event record itself.
    """
    log_info("%s requested deletion of event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion delete event

#region Clean Up Bouts
def cleanup_bouts(event_id, removed_wrestler_ids):
    """
    Helper function to remove bouts for wrestlers who have been removed from the event roster.
    """
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion clean up bouts

#region Auto Regenerate Bouts
def regenerate_bouts_if_unlocked(event_id, trigger_reason=None, event=None):
    """
    Delete existing bouts and regenerate them when the event is unlocked.
    Returns True if regeneration occurred, otherwise False.
    """
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion auto regenerate bouts

#region Purge External Team Wrestlers
def purge_external_team_wrestlers(event_id):
    """
    Deletes wrestlers belonging to external teams from the given event.
    Also deletes any related bouts and event roster entries.
    """
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    log_info("Purged %s external wrestlers from event %s", len(wrestler_ids), event_id)
#endregion purge external team wrestlers

#region Purge Absentee Bouts
@events_bp.route('/events/purge_absentee_bouts', methods=['POST'])
@login_required
@permission_required('event_edit')
def purge_absentee_bouts():
    """
    Remove bouts for wrestlers who have been removed from the roster for a specific event.
    This route is designed for Event Admins and cleans up any bouts associated
    with wrestlers removed from the event.
    """
    log_info("%s is attempting to purge absentee bouts", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion purge absentee bouts

#region Search Wrestlers
@events_bp.route('/search_wrestlers/<int:event_id>', methods=['GET'])
@login_required
@permission_required('roster_view_subset')
def search_wrestlers(event_id):
    """
    Fetch wrestlers matching the query and belonging to teams participating in the event
    """
    log_info("%s is searching among wrestlers in event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion search wrestlers

#region Create Wrestler and Add to Event
@events_bp.route('/create_wrestler/<int:event_id>', methods=['POST'])
@login_required
@permission_required('roster_edit')
def create_wrestler(event_id):
    """
    Creates a new wrestler in the main roster for the selected team,
    and adds the wrestler to the event attendance.
    Validates that no duplicate wrestler (same name on same team) exists.
    """
    log_info(
        "%s is creating a new wrestler '%s' for team %s on event %s",
        log_user(), name, team_id, event_id
    )
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion create wrestler and add to event

#region Bout List Print
@events_bp.route('/bout_list_print/<int:event_id>')
@login_required
@permission_required('event_view')
def bout_list_print(event_id):
    """
    Fetch and display a print-friendly bout list for the selected event.
    """
    log_info("%s is printing bout list for event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion bout list print

#region Bout List CSV Download
@events_bp.route('/bout_list_csv/<int:event_id>')
@login_required
@permission_required('event_view')
def bout_list_csv(event_id):
    """
    Generate and download a CSV file of the requested bout-list section.
    """
    log_info("%s is downloading bout list CSV for event %s", log_user(), event_id)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
#endregion bout list csv
