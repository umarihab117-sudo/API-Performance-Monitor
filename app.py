
from flask import Flask, render_template, jsonify

from database import (
    create_table,
    get_all_logs,
    get_statistics
)

from monitor import (
    start_monitoring,
    check_api,
    APIS
)


app = Flask(__name__)


# Create database table
create_table()


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/api/logs")
def logs():

    data = get_all_logs()

    return jsonify([
        dict(row) for row in data
    ])


@app.route("/api/statistics")
def statistics():

    return jsonify(get_statistics())


@app.route("/api/check")
def manual_check():

    for api in APIS:

        check_api(api)

    return jsonify({
        "message": "All APIs checked successfully"
    })


if __name__ == "__main__":

    start_monitoring()

    app.run(
        debug=False,
        use_reloader=False
    )
