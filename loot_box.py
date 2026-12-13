from random import choice, randint


def open_box():
    gold = randint(20, 100)
    item = choice(['Potion', 'Scroll', 'Gem'])
    return (gold, item)


if __name__ == '__main__':
    print('Test loot:', open_box())
