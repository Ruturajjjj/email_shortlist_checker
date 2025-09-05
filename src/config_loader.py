import json

def loadConfig(path="config/config.json"):
    """ To Load the configuration file"""
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Config file not found at {path}")
        return None