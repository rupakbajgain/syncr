import subprocess
import time
import signal
import sys
from watchfiles import watch

WATCHED_DIR = 'src'

def start_flask():
    return subprocess.Popen(['python', 'src/serve.py'])

def watch_and_reload():
    proc = start_flask()

    def shutdown(signum=None, frame=None):
        print("\n🛑 Shutting down...")
        proc.terminate()  # or proc.kill()
        proc.wait()
        sys.exit(0)

    # Handle Ctrl+C
    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    print("🔁 Watching for changes... Press Ctrl+C to stop.")
    try:
        for changes in watch(WATCHED_DIR):
            print("🔁 Change detected:", changes)
            proc.terminate()
            proc.wait()
            time.sleep(0.3)
            proc = start_flask()
    except Exception as e:
            print("❌ Error occurred:", e)
            shutdown()

if __name__ == "__main__":
    watch_and_reload()
