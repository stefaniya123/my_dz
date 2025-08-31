# Задание № 1

def read_recipes():
    cook_book = {}
    with open('files/recipes.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()

    i = 0
    while i < len(lines):
        dish_name = lines[i].strip()
        i += 1

        if not dish_name:
            continue

        ingredient_count = int(lines[i].strip())
        i += 1

        ingredients = []
        for _ in range(ingredient_count):
            if i >= len(lines):
                break
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            parts = line.split(' | ')
            if len(parts) == 3:
                ingredient_name, quantity, measure = parts
                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': int(quantity),
                    'measure': measure
                })
            i += 1

        cook_book[dish_name] = ingredients

    return cook_book


# Вывод результата
cook_book = read_recipes()
# print(cook_book)


# Задание № 2


def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}  # Словарь для результата

    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' не найдено в cook_book")
            continue  # Пропускаем несуществующее блюдо

        for ingredient in cook_book[dish]:
            ingredient_name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count  # Умножаем на количество человек
            measure = ingredient['measure']

            if ingredient_name in shop_list:
                # Если ингредиент уже есть — прибавляем количество
                shop_list[ingredient_name]['quantity'] += quantity
            else:
                # Если нет — добавляем новый ингредиент
                shop_list[ingredient_name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list


result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)
print(result)