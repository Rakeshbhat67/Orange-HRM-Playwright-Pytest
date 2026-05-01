import yaml

def load_test_data():
    with open("test_data/test_data.yaml") as f:
        return yaml.safe_load(f)