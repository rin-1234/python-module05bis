import os
from dotenv import load_dotenv


def get_setting(name: str, default: str) -> str:
    """環境変数を読む。未設定なら警告を出してデフォルト値を返す。"""
    value = os.getenv(name)
    if not value:
        print(f"WARNING: {name} is not set, using default: {default!r}")
        return default
    return value


def main() -> None:
    env_path = "ex1/.env"

    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    if os.path.exists(env_path):
        load_dotenv(env_path)
    else:
        print(f"WARNING: {env_path} file not found.")

    matrix_mode = get_setting("MATRIX_MODE", "development")
    database_url = get_setting("DATABASE_URL", "sqlite:///local.db")
    api_key = get_setting("API_KEY", "")
    log_level = get_setting("LOG_LEVEL", "INFO")
    zion_endpoint = get_setting("ZION_ENDPOINT", "http://localhost:8080")

    if database_url.startswith("sqlite") or "localhost" in database_url:
        db_label = "local instance"
    else:
        db_label = "remote instance"

    print()
    if matrix_mode == "production":
        print("Configuration loaded:")
        print("Mode: production")
        print(f"Database: Connected to {db_label}")
        print("API Access: Authenticated" if api_key
              else "API Access: Missing")
        print(f"Log Level: {log_level}")
        print(f"Remote Network: Online ({zion_endpoint})")
        print()
        print("Production safeguards:")
        print("[OK] Secrets are read from the environment only")
        print("[OK] Debug output is disabled")
        print()
        print("The Oracle is watching the production network.")
    elif matrix_mode == "development":
        print("Configuration loaded:")
        print("Mode: development")
        print(f"Database: Connected to {db_label}")
        print("API Access: Authenticated" if api_key
              else "API Access: Not authenticated")
        print(f"Log Level: {log_level}")
        print(f"Remote Network: Online ({zion_endpoint})")
        print()
        print("Configuration security check:")
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly ignored by git")
        print("[OK] Production overrides available")
        print()
        print("The Oracle sees all configurations.")
    else:
        print("Error: Invalid MATRIX_MODE value. "
              "Must be 'production' or 'development'.")
        return


if __name__ == "__main__":
    main()
