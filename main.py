
import os
from flask import Flask, send_file
from src.issues import issues_bp
from src.database import create_tables

app = Flask(__name__)

# Create database and tables
create_tables()

# Register the Blueprint
app.register_blueprint(issues_bp)

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/app.js")
def app_js():
    return send_file('src/app.js')

@app.route("/dirPagination.js")
def dir_pagination_js():
    return send_file('src/dirPagination.js')

def main():
    # Use 0.0.0.0 to make the server accessible from outside the container
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

if __name__ == "__main__":
    main()
