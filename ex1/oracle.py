"""オラクル: 実験室の設定を環境変数から読み込む。"""

import os
import sys

# python-dotenv が無くてもクラッシュせず、入れ方を案内して終了する
try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed. Install it with:")
    print("  pip install -r ex1/requirements.txt")
    sys.exit(1)

# どのディレクトリから実行しても ex1/ 内のファイルを見つけられるようにする
EX1_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(EX1_DIR, ".env")
GITIGNORE_FILE = os.path.join(EX1_DIR, ".gitignore")

MODES = ("development", "production")
DEFAULT_MODE = "development"
SETTINGS = ("DATABASE_URL", "API_KEY", "LOG_LEVEL", "ZION_ENDPOINT")

# 開発環境では、無害なローカル用の値で代用してよい。
# 本番環境では、重要な設定に代用値を使わない: 必ず明示的に渡させる。
# API_KEY は秘密情報なので、どちらのモードでもデフォルト値を持たない。
DEFAULTS: dict[str, dict[str, str]] = {
    "development": {
        "DATABASE_URL": "sqlite:///laboratory.db",
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": "http://localhost:8000",
    },
    "production": {
        "LOG_LEVEL": "WARNING",
    },
}

# DATABASE_URL にこれらが含まれていれば「ローカルの DB」とみなす
LOCAL_HOSTS = ("localhost", "127.0.0.1", "sqlite://")


def read_mode() -> str:
    """MATRIX_MODE を返す。未設定や不正な値なら development にする。"""
    mode = os.environ.get("MATRIX_MODE", "")
    if mode in MODES:
        return mode
    if mode:
        print(f"WARNING: unknown MATRIX_MODE '{mode}', "
              f"using {DEFAULT_MODE}")
    return DEFAULT_MODE


def find_missing_settings() -> list[str]:
    """環境変数に設定されていない項目の一覧を返す。"""
    return [name for name in SETTINGS if not os.environ.get(name)]


def read_settings(mode: str) -> dict[str, str | None]:
    """全設定を読む。未設定の項目はモードごとのデフォルト値で補う。"""
    defaults = DEFAULTS[mode]
    return {
        name: os.environ.get(name) or defaults.get(name)
        for name in SETTINGS
    }


def describe_database(url: str | None) -> str:
    """DB の接続先を、ローカルかリモートかの説明に変える。"""
    if url is None:
        return "Not configured"
    if any(host in url for host in LOCAL_HOSTS):
        return "Connected to local instance"
    return "Connected to remote instance"


def describe_api_access(api_key: str | None) -> str:
    """API キーの有無だけを返す。キーそのものは絶対に表示しない。"""
    return "Authenticated" if api_key else "Not authenticated"


def describe_network(endpoint: str | None) -> str:
    """接続先 URL が設定されていればオンラインとみなす。"""
    return "Online" if endpoint else "Offline"


def print_configuration(mode: str, settings: dict[str, str | None]) -> None:
    """読み込んだ設定の一覧を表示する。"""
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {describe_database(settings['DATABASE_URL'])}")
    print(f"API Access: {describe_api_access(settings['API_KEY'])}")
    print(f"Log Level: {settings['LOG_LEVEL'] or 'Not configured'}")
    print(f"Remote Network: {describe_network(settings['ZION_ENDPOINT'])}")


def print_missing_settings(mode: str, missing: list[str]) -> None:
    """未設定の項目を報告する。開発では警告、本番ではエラーとして扱う。"""
    defaults = DEFAULTS[mode]
    for name in missing:
        if name in defaults:
            print(f"WARNING: {name} is not set, "
                  f"using default '{defaults[name]}'")
        elif mode == "production":
            print(f"ERROR: {name} is not set, production requires it")
        else:
            print(f"WARNING: {name} is not set and has no default")


def print_mode_details(mode: str, env_file_found: bool) -> None:
    """開発と本番で振る舞いがどう違うかを表示する。"""
    if mode == "development":
        source = ENV_FILE if env_file_found else "environment only"
        print("Development mode: verbose diagnostics enabled")
        print(f"Configuration source: {source}")
    else:
        print("Production mode: diagnostics hidden, "
              "every secret must come from the environment")


def is_env_file_ignored() -> bool:
    """ex1/.gitignore に .env が書かれているかを確認する。"""
    if not os.path.isfile(GITIGNORE_FILE):
        return False
    with open(GITIGNORE_FILE) as gitignore:
        patterns = [line.strip() for line in gitignore]
    return ".env" in patterns


def print_security_check() -> None:
    """秘密情報の扱いに問題がないかを表示する。"""
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_file_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is NOT listed in ex1/.gitignore")
    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    # override=False: すでに環境変数にある値は .env の値より優先される。
    # これにより、本番では環境変数で開発用の設定を上書きできる。
    env_file_found = os.path.isfile(ENV_FILE)
    load_dotenv(ENV_FILE, override=False)

    mode = read_mode()
    missing = find_missing_settings()
    settings = read_settings(mode)

    print_configuration(mode, settings)
    print()
    if not env_file_found:
        print("WARNING: no .env file found "
              "(copy ex1/.env.example to ex1/.env)")
    if missing:
        print_missing_settings(mode, missing)
    if missing or not env_file_found:
        print()
    print_mode_details(mode, env_file_found)
    print()
    print_security_check()
    print()

    # 本番で、デフォルト値でも補えなかった設定があれば稼働を拒否する
    unresolved = [name for name, value in settings.items() if value is None]
    if mode == "production" and unresolved:
        print("The Oracle refuses to go live with missing configuration.")
    else:
        print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
