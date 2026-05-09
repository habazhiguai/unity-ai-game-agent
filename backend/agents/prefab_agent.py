import json

def generate_prefabs(plan):

    prefab_config = {
        "enemy": {
            "hp": 100,
            "speed": 3,
            "damage": 10
        },
        "player": {
            "hp": 200,
            "speed": 5
        }
    }

    path = "generated/prefabs.json"

    with open(path, "w") as f:
        json.dump(prefab_config, f, indent=2)

    return path
