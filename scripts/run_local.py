import sys
import os

# Add root directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def load_env(env_path):
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ[k.strip()] = v.strip()

if __name__ == "__main__":
    env_name = sys.argv[1] if len(sys.argv) > 1 else "dev"
    env_file = os.path.join(os.path.dirname(__file__), "..", "config", f"{env_name}.env")
    
    print(f"--> Loading environment config from: {env_file}")
    load_env(env_file)
    
    from src.app import app
    print(f"--> Starting Flask app in [{os.getenv('APP_ENV')}] mode with log level [{os.getenv('LOG_LEVEL')}]...")
    app.run(host="0.0.0.0", port=5000)
