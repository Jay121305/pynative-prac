def add_and_remove_fruit(fruits, new_fruit):
    updated_fruits = fruits.copy()
    updated_fruits.append(new_fruit)
    if len(updated_fruits) > 1:
        updated_fruits.pop(1)
    return updated_fruits
