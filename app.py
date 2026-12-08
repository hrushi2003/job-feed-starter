from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load("data/jobs.json")

@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() != "false"
    results = search(
        JOBS,
        city=request.args.get("city"),
        role_contains=request.args.get("q"),
        fresher_only=fresher,
    )
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)