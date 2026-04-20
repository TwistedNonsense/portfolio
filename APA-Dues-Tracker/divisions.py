# routes/divisions.py

from utils.logging_helpers import log_info, log_warning, log_error, log_user
from utils.log_colors import *
from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required
from models import db, Division, Session, Year, SessionDivision, SessionTeam, Week
from sqlalchemy import desc
from sqlalchemy.orm import joinedload
from collections import defaultdict

divisions_bp = Blueprint('divisions', __name__)

#region view_divisions
@divisions_bp.route('/divisions')
@login_required
def view_divisions():
    log_info("%s is viewing divisions list...", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return render_template(
        'divisions.html',
        title="Divisions List",
        sessions=sessions,
        default_session=default_session,
        counties=counties,
        divisions=divisions
    )
#endregion

#region get_divisions_by_session
@divisions_bp.route('/get_divisions_by_session/<int:session_id>')
@login_required
def get_divisions_by_session(session_id):
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return jsonify(results)
#endregion

#region update_division
@divisions_bp.route('/divisions/update', methods=['POST'])
@login_required
def update_division():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    db.session.commit()
    return jsonify({'success': True})
#endregion
