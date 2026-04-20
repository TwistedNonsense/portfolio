# routes/dues.py

from utils.logging_helpers import log_info, log_warning, log_error, log_user
from utils.log_colors import *
from flask import Blueprint, render_template, request, flash, jsonify, redirect, session, url_for
from flask_login import login_required
from sqlalchemy import func
from models import db, Division, Team, DuesRecord, Week, Year, Session, SessionDivision, SessionTeam
from datetime import datetime

dues_bp = Blueprint('dues', __name__)

#region dues_mgmt
@dues_bp.route('/dues_mgmt', methods=['GET'])
@login_required
def dues_mgmt():
    log_info(
        "%s is accessing dues management...",
        log_user()
    )
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return render_template(
        "dues_mgmt.html",
        divisions=divisions,
        sessions=sessions,
        selected_division_id=int(division_id),
        selected_session_id=int(session_id),
        teams=team_data,
        years=years,
        current_week_id=current_week_id,
        current_date=datetime.today().strftime('%Y-%m-%d')
    )
#endregion

#region get_teams
@dues_bp.route('/get_teams/<int:division_id>')
def get_teams(division_id):
    log_info("Retrieving teams...")
    session_id = request.args.get('session_id', type=int)

    if not session_id:
        return jsonify([])

    teams = (
        db.session.query(SessionTeam)
        .filter_by(division_id=division_id, session_id=session_id)
        .all()
    )

    return jsonify([
        {'id': st.team_id, 'team_name': st.team_name}
        for st in teams
    ])
#endregion

#region get_sessions
@dues_bp.route('/get_sessions/<int:year_id>')
def get_sessions(year_id):
    log_info("Retrieving sessions...")
    sessions = Session.query.filter_by(year_id=year_id).all()
    return jsonify([{'id': s.id, 'name': s.name} for s in sessions])
#endregion

#region get_weeks
@dues_bp.route('/get_weeks/<int:session_id>')
def get_weeks(session_id):
    log_info("Retrieving weeks...")
    weeks = Week.query.filter_by(session_id=session_id).order_by(Week.week_number).all()
    return jsonify([{'id': w.id, 'number': w.week_number} for w in weeks])
#endregion

#region record_dues
@dues_bp.route('/record_dues', methods=['POST'])
@login_required
def record_dues():
    log_info("%s is attempting to record dues...", log_user())
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    flash('Dues payment recorded successfully.', 'success')
    return redirect(request.headers.get("Referer") or url_for('stats.view_stats'))
#endregion

#region get_team_history
@dues_bp.route('/get_team_history/<int:team_id>')
def get_team_history(team_id):
    """
    This is what generates the results in the expandable sub-table on the Dues Mgmt page.
    """
    log_info(
        "Retrieving payment history for team %s",
        team_id
    )
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return render_template(
        'partials/_team_payment_history.html', 
        team=team, 
        records=dues_records
    )
#endregion

#region dues_summary_table
@dues_bp.route('/dues_summary_table')
def dues_summary_table():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    except Exception as e:
        log_error("Error in dues_summary_table: %s", str(e))
        traceback.print_exc()
        return jsonify({'error': 'Internal server error'}), 500
#endregion 

#region get_oldest_unpaid_week
@dues_bp.route('/get_oldest_unpaid_week')
def get_oldest_unpaid_week():
    team_id = request.args.get('team_id', type=int)
    session_id = request.args.get('session_id', type=int)
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    if not unpaid_weeks:
        return jsonify({'week_id': None})
    return jsonify({'week_id': unpaid_weeks[0].id})
#endregion

#region record_division_dues
@dues_bp.route('/record_division_dues', methods=['POST'])
@login_required
def record_division_dues():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    log_info("%s is attempting to submit batch Division dues", log_user())
    log_info(
        "Processing batch dues submissions for Division %s, Session %s, Week %s",
        hl_div_id,
        hl_session_id,
        hl_week_id
    )
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    flash(f"Division dues recorded. {total_saved} saved, {total_skipped} skipped due to existing records.", "success")
    return redirect(request.referrer or url_for("dues.dues_mgmt"))
#endregion

#region get_dues_status
@dues_bp.route('/get_dues_status')
def get_dues_status():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return jsonify(results)
#endregion

#region get_division_weeks
"""
This is used by the Division Payment button & functions.
"""
@dues_bp.route('/get_division_weeks')
def get_division_weeks():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    log_info(
        "Fetching weeks for Session %s, Division %s",
        hl_session_id,
        hl_division_id
    )
    return jsonify([{'id': w.id, 'number': w.week_number} for w in limited_weeks])
#endregion

#region get_division_weeks_status
@dues_bp.route('/get_division_weeks_status')
def get_division_weeks_status():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return jsonify(week_status)
#endregion

#region get_division_modal_rows
@dues_bp.route('/get_division_modal_rows')
def get_division_modal_rows():
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    return render_template('partials/_division_modal_rows.html', teams=session_team_links)
#endregion

#region update_dues_note
@dues_bp.route('/update_dues_note', methods=['POST'])
@login_required
def update_dues_note():
    """
    This pertains to the note icon button in the payment history table
    """
    data = request.get_json()
    record_id = data.get('record_id')
    note = data.get('note', '').strip()

    record = DuesRecord.query.get(record_id)
    if not record:
        return jsonify({'success': False, 'error': 'Record not found'}), 404

    record.note = note
    db.session.commit()
    return jsonify({'success': True})
#endregion
