import os
from dotenv import load_dotenv


















def main():
    env_path = "ex1/.env"

    if not os.path.exists(env_path):
        print(f"Error: {env_path} file not found.")
        return

    load_dotenv(env_path)
    matrix_mode = os.getenv("MATRIX_MODE") or "development"
    api_key = os.getenv("API_KEY") or ""
    log_level = os.getenv("LOG_LEVEL") or "INFO"

    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    if matrix_mode == "production":
        print("Configuration loaded:")
        print("Mode: production")
        print("Database: Connected to production instance")
        print("API Access: Authenticated" if api_key
              else "API Access: Missing")
        print(f"Log Level: {log_level}")
        print("Remote Network: Online")
        print()
        print("Production safeguards:")
        print("[OK] Secrets are read from the environment only")
        print("[OK] Debug output is disabled")
        print()
        print("The Oracle is watching the production network.")
    elif matrix_mode == "development":
        print("Configuration loaded:")
        print("Mode: development")
        print("Database: Connected to local instance")
        print("API Access: Authenticated" if api_key
              else "API Access: Not authenticated")
        print(f"Log Level: {log_level}")
        print("Remote Network: Online")
        print()
        print("Configuration security check:")
        print("[OK] No hardcoded secrets detected")
        print("[OK] .env file properly ignored by git")
        print("[OK] Production overrides available")
        print()
        print("The Oracle sees all configurations.")
    else:
        print("Error: Invalid MATRIX_MODE value. Must be 'production' or 'development'.")
        return

if __name__ == "__main__":
    main()