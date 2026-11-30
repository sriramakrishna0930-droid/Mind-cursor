import subprocess, os, sys, time

env = os.environ.copy()
env["DATABASE_URL"]     = "postgresql://postgres:MindCursor2026!@localhost:5432/mindcursor"
env["ADMIN_EMAIL"]      = "mindcursor.admin@gmail.com"
env["ADMIN_PASSWORD"]   = "Admin@Mind2026!"
env["PW_PEPPER"]        = "mindcursor$"
env["PYTHONIOENCODING"] = "utf-8"

proc = subprocess.Popen(
    [sys.executable, "backend/server.py"],
    env=env,
    cwd=os.path.dirname(os.path.abspath(__file__))
)
print(f"Server started — PID {proc.pid}")
print("URL: http://127.0.0.1:5000")
proc.wait()
