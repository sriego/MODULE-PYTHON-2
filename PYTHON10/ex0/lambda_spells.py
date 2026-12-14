#!/usr/bin/env python3
from typing import List, Dict, Any


def artifact_sorter(artifacts: List[Dict[str, Any]]) -> List[Dict[Any, Any]]:
    return sorted(artifacts, key=lambda x: x["power"])


def power_filter(mages: List[Dict[str, Any]], min_power: int
                 ) -> List[Dict[Any, Any]]:
    return list(filter(lambda x: x['power'] >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: List[Dict[str, Any]]) -> Dict[str, Any]:
    max_power = max(mages, key=lambda x: x['power'])['power']
    min_power = min(mages, key=lambda x: x['power'])['power']
    avg_power = sum(map(lambda x: x['power'], mages)) / len(mages)

    return {'max_power': max_power,
            'min_power': min_power,
            'avg_power': avg_power}


if __name__ == "__main__":
    artifacts = [{'name': 'Shadow Blade', 'power': 106, 'type': 'accessory'},
                 {'name': 'Light Prism', 'power': 115, 'type': 'weapon'},
                 {'name': 'Lightning Rod', 'power': 79, 'type': 'weapon'},
                 {'name': 'Light Prism', 'power': 104, 'type': 'accessory'}]
    mages = [{'name': 'Riley', 'power': 93, 'element': 'earth'},
             {'name': 'Alex', 'power': 82, 'element': 'shadow'},
             {'name': 'Alex', 'power': 50, 'element': 'wind'},
             {'name': 'Jordan', 'power': 84, 'element': 'lightning'},
             {'name': 'Phoenix', 'power': 85, 'element': 'fire'}]
    spells = ['fireball', 'shield', 'earthquake', 'darkness']

    print("Testing artifact sorter...")
    print("Before:")
    print(artifacts)
    print("After:")
    print(artifact_sorter(artifacts))

    print("\nTesting power filter...")
    print("Before:")
    print(mages)
    print("After:")
    print(power_filter(mages, 90))

    print("\nTesting spell transformer...")
    print("Before:")
    print(spells)
    print("After:")
    print(spell_transformer(spells))

    print("\nTesting mage stats...")
    print("Before:")
    print(mages)
    print("After:")
    print(mage_stats(mages))
