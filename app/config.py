from pathlib import Path
import yaml


CONFIG_PATH = Path(
    "config/config.yaml"
)


def load_config():

    with open(CONFIG_PATH, "r") as file:

        return yaml.safe_load(file)



config = load_config()