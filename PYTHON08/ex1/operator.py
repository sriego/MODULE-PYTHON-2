#!/usr/bin/env python3

def help_install():
    print("Install with pip:")
    print("Inside a venv")
    print("pip install -r requirements.txt")
    print("cd .. ; python3 -m ex1.operator")

    print("\nInstall with Poetry:")
    print("poetry install")
    print("poetry run python operator.py\n")


try:
    import pandas
except ImportError:
    print("Error. Pandas is not install\n")
    help_install()
    exit()

try:
    import requests
except ImportError:
    print("Error. requests is not install\n")
    help_install()
    exit()

try:
    import matplotlib
    from matplotlib import pyplot
except ImportError:
    print("Error. matplotlib is not install\n")
    help_install()
    exit()

if __name__ == "__main__":
    print("OPERATOR STATUS: Loading programs...\n")

    print("Checking dependencies:")
    print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    print(f"[OK] requests ({requests.__version__}) - Network access ready")
    print(f"[OK] matplotlib ({matplotlib.__version__}) - Visualization ready")

    print("\nAnalyzing Matrix data...")
    url = "https://pokeapi.co/api/v2/pokemon?limit=20"
    response = requests.get(url)
    data = response.json()

    print("Processing 20 data points...")
    pokemon_list = data["results"]
    names = []
    attacks = []

    for p in pokemon_list:
        poke_data = requests.get(p["url"]).json()
        names.append(poke_data["name"])
        attack_stat = poke_data["stats"][1]["base_stat"]
        attacks.append(attack_stat)

    df = pandas.DataFrame({"name": names, "attack": attacks})

    print("Generating visualization...")
    pyplot.figure(figsize=(12, 6))
    pyplot.bar(df["name"], df["attack"], color="skyblue")
    pyplot.xlabel("Pokémon")
    pyplot.ylabel("Attack")
    pyplot.title("Pokémon Attack Stats")
    pyplot.xticks(rotation=45)
    pyplot.tight_layout()
    img = "matrix_analysis.png"
    pyplot.savefig(img)
    pyplot.close()

    print("\nAnalysis complete!")
    print(f"Results saved to: {img}")
