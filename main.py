from json import dump, load
from datetime import datetime
from loot_box import open_box

try:
    with open('save.json', 'r', encoding='utf-8') as f:
        data = load(f)
except FileNotFoundError:
    data = { 'gold': 0, 'bag': [], 'last_opened': '' }

gold, item = open_box()

data['gold'] += gold
data['bag'].append(item)
data['last_opened'] = datetime.now().strftime('%Y-%m-%d %H:%M')

with open('save.json', 'w', encoding='utf-8') as f:
    dump(data, f, indent=4)

print(f'You opened the daily loot box and found {gold} gold and a {item}!')
print(f'Total Gold: {data["gold"]}')
print(f'Bag: {data["bag"]}')
print(f'Last Opened: {data["last_opened"]}')
