
from flask import Blueprint, request, jsonify
from src.database import get_db
import time

issues_bp = Blueprint('issues', __name__)

@issues_bp.route("/health")
def health():
    return jsonify({"status": "ok"})

@issues_bp.route('/issues', methods=['GET'])
def get_issues():
    db = get_db()
    cursor = db.cursor()

    # Base query
    query = "SELECT * FROM issues"
    count_query = "SELECT COUNT(*) FROM issues"
    filters = []
    params = []

    # Search and filter
    if 'title' in request.args:
        filters.append("title LIKE ?")
        params.append(f"%{request.args['title']}%")
    if 'status' in request.args:
        filters.append("status = ?")
        params.append(request.args['status'])
    if 'priority' in request.args:
        filters.append("priority = ?")
        params.append(request.args['priority'])
    if 'assignee' in request.args:
        filters.append("assignee LIKE ?")
        params.append(f"%{request.args['assignee']}%")

    if filters:
        query += " WHERE " + " AND ".join(filters)
        count_query += " WHERE " + " AND ".join(filters)

    # Get total count for pagination
    cursor.execute(count_query, params)
    total = cursor.fetchone()[0]

    # Sorting
    sort_by = request.args.get('sort_by', 'updatedAt')
    sort_order = request.args.get('sort_order', 'desc').upper()
    if sort_by not in ['id', 'title', 'status', 'priority', 'assignee', 'createdAt', 'updatedAt']:
        sort_by = 'updatedAt' # Default sort
    if sort_order not in ['ASC', 'DESC']:
        sort_order = 'DESC'
    query += f" ORDER BY {sort_by} {sort_order}"

    # Pagination
    page = int(request.args.get('page', 1))
    pageSize = int(request.args.get('pageSize', 10))
    offset = (page - 1) * pageSize
    query += f" LIMIT {pageSize} OFFSET {offset}"

    cursor.execute(query, params)
    issues = cursor.fetchall()
    db.close()

    return jsonify({
        'issues': [dict(ix) for ix in issues],
        'total': total
    })


@issues_bp.route('/issues/<int:issue_id>', methods=['GET'])
def get_issue(issue_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM issues WHERE id = ?", (issue_id,))
    issue = cursor.fetchone()
    db.close()
    if issue:
        return jsonify(dict(issue))
    return jsonify({"error": "Issue not found"}), 404

@issues_bp.route('/issues', methods=['POST'])
def create_issue():
    new_issue = request.get_json()
    db = get_db()
    cursor = db.cursor()

    current_time = int(time.time())

    cursor.execute("INSERT INTO issues (title, status, priority, assignee, createdAt, updatedAt) VALUES (?, ?, ?, ?, ?, ?)", 
                   (new_issue['title'], new_issue['status'], new_issue['priority'], new_issue['assignee'], current_time, current_time))
    db.commit()
    new_id = cursor.lastrowid
    db.close()

    return jsonify({'id': new_id}), 201

@issues_bp.route('/issues/<int:issue_id>', methods=['PUT'])
def update_issue(issue_id):
    issue_update = request.get_json()
    db = get_db()
    cursor = db.cursor()

    current_time = int(time.time())

    cursor.execute("UPDATE issues SET title = ?, status = ?, priority = ?, assignee = ?, updatedAt = ? WHERE id = ?",
                   (issue_update['title'], issue_update['status'], issue_update['priority'], issue_update['assignee'], current_time, issue_id))
    db.commit()
    db.close()

    return jsonify({"message": "Issue updated"})
