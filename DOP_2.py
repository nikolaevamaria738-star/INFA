import yaml

with open('schedule1.yaml', 'r', encoding='utf-8') as f:
    text = yaml.safe_load(f)
print(text)
