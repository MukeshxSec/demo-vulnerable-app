from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(
            name="Pipeline Gate demo application",
            endpoints=["GET /health", "POST /login", "GET /search"],
        )

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    @app.post("/login")
    def login():
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            payload = {}

        username = payload.get("username")
        password = payload.get("password")
        if not isinstance(username, str) or not username.strip():
            return jsonify(error="username is required"), 400
        if not isinstance(password, str) or not password:
            return jsonify(error="password is required"), 400

        return (
            jsonify(
                authenticated=False,
                message="Demo authentication is not configured.",
            ),
            501,
        )

    @app.get("/search")
    def search():
        return jsonify(query=request.args.get("q", ""), results=[])

    return app
