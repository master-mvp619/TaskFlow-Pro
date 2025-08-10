from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from .forms import TaskForm
from .models import Task
from . import db

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.get('/')
@login_required
def dashboard():
    q = request.args.get('q', '').strip()
    status = request.args.get('status', '')
    priority = request.args.get('priority', '')
    query = Task.query.filter_by(user_id=current_user.id)
    if q:
        query = query.filter(Task.title.ilike(f'%{q}%'))
    if status in ('open','done'):
        query = query.filter(Task.done == (status == 'done'))
    if priority in ('alta','media','baja'):
        query = query.filter_by(priority=priority)
    tasks = query.order_by(Task.created_at.desc()).all()
    return render_template('dashboard.html', tasks=tasks)

@tasks_bp.route('/tasks', methods=['GET','POST'])
@login_required
def tasks():
    form = TaskForm()
    if form.validate_on_submit():
        t = Task(title=form.title.data, description=form.description.data,
                 priority=form.priority.data, user_id=current_user.id)
        db.session.add(t)
        db.session.commit()
        flash('Tarea creada', 'success')
        return redirect(url_for('tasks.dashboard'))
    return render_template('tasks.html', form=form)

@tasks_bp.post('/tasks/<int:task_id>/toggle')
@login_required
def toggle(task_id):
    t = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    t.done = not t.done
    db.session.commit()
    return redirect(url_for('tasks.dashboard'))

@tasks_bp.post('/tasks/<int:task_id>/delete')
@login_required
def delete(task_id):
    t = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(t)
    db.session.commit()
    flash('Tarea eliminada', 'info')
    return redirect(url_for('tasks.dashboard'))
