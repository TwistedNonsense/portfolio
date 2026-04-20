# routes/auth.py

from utils.logging_helpers import log_info, log_warning, log_error, log_critical
from utils.log_colors import *
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import User
from models import db 

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Setup Login Manager
login_manager = LoginManager()
login_manager.login_view = 'auth.login' 

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

#region Login
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')     

        log_info("Attempting login for username  '%s'", bold_orange(username))   
        '''
        ╔═══════════════════════════════════╗
        ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
        ╚═══════════════════════════════════╝
        '''
        if user and user.check_password(password):
            log_info("Password correct for user ID '%s'", log_userid)
            login_user(user)
            flash('Logged in successfully.', 'success')
            return redirect(url_for('stats.view_stats'))  
        else:
            log_warning("Failed login attempt for %s", bold_orange(username))
            flash('Invalid username or password.', 'danger')

    return render_template('auth/login.html')
#endregion

#region Logout
@auth_bp.route('/logout')
@login_required
def logout():
    user_id = current_user.id
    username = current_user.username
    '''
    ╔═══════════════════════════════════╗
    ║  SANITIZED FOR EXAMPLE PORTFOLIO  ║
    ╚═══════════════════════════════════╝
    '''
    logout_user()
    log_info("%s (%s) has logged out", bold_orange(username), orange(user_id))
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
#endregion
