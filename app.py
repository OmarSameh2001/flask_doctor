from flask import Flask

def create_app():
    app = Flask(__name__)

    @app.get("/")
    def health():
        return {"status": "ok", "service": "Trust Systems API"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)
