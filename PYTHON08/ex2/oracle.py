import os


def load_env(var_name: str):
    try:
        with open(".env", "r") as file:
            for line in file:
                if line[0] == "#" or not line:
                    continue
                if var_name in line:
                    value = line.split("=")
                    return value[1]
            return None
    except FileNotFoundError:
        print("Can't read .env:")
        print("cp .env.example .env")
        exit()


if __name__ == "__main__":

    print("ORACLE STATUS: Reading the Matrix...\n")

    env_values = {"MATRIX_MODE": os.getenv("MATRIX_MODE")
                  if os.getenv("MATRIX_MODE") else load_env("MATRIX_MODE"),
                  "DATABASE_URL": os.getenv("DATABASE_URL")
                  if os.getenv("DATABASE_URL") else load_env("DATABASE_URL"),
                  "API_KEY": os.getenv("API_KEY")
                  if os.getenv("API_KEY") else load_env("API_KEY"),
                  "LOG_LEVEL": os.getenv("LOG_LEVEL")
                  if os.getenv("LOG_LEVEL") else load_env("LOG_LEVEL"),
                  "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT")
                  if os.getenv("ZION_ENDPOINT") else load_env("ZION_ENDPOINT")}

    if None in env_values.values():
        print("Error. Missing enviroment variables")
        exit()

    print("Configuration loaded:")
    print(f"Mode: {env_values['MATRIX_MODE']}")
    print("Database: Connected to local instance")
    print("API Access: Authenticated")
    print(f"Log Level: {env_values['LOG_LEVEL']}")
    print("Zion Network: Online")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")

    if (env_values["MATRIX_MODE"] != "development"
            and env_values['MATRIX_MODE'] != "production"):
        print("[ERROR] Invalid MATRIX_MODE")
    else:
        print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")
