base_points = 15
MAX_VOLUME = 9
items = {
    'r': (25, 3), 'p': (15, 2), 'a': (15, 2), 'm': (20, 2),
    'i': (5, 1), 'k': (15, 1), 'x': (20, 3), 't': (25, 1),
    'f': (15, 1), 'd': (10, 1), 's': (20, 2), 'c': (20, 2)  
}
required_points = (sum(price for price, volume in items.values())-base_points) // 2


def knapsack_all_valid_combinations(items, max_volume, required_points):
    dp = [[] for _ in range(max_volume + 1)]
    dp[0] = [[]] 
    
    all_valid_combinations = []
    
    for item_name, (price, volume) in items.items():
        for cap in range(max_volume, volume - 1, -1):
            for prev_combo in dp[cap - volume]:
                new_combo = prev_combo + [item_name]
                new_combo_volume = sum(items[item][1] for item in new_combo)
                
                if new_combo_volume <= max_volume:
                    dp[cap].append(new_combo)
                    
                    total_price = sum(items[item][0] for item in new_combo)
                    if total_price > required_points and 'i' in new_combo:
                        all_valid_combinations.append(new_combo.copy())
    
    return all_valid_combinations

all_valid = knapsack_all_valid_combinations(items, MAX_VOLUME, required_points)
print(f"Требуется очков: {required_points}")
print(f"Максимальный объем: {MAX_VOLUME}")

seen = set()    
unique_combinations = []
for combo in all_valid:
    combo_tuple = tuple(sorted(combo))
    if combo_tuple not in seen:
        seen.add(combo_tuple)
        total_price = sum(items[item][0] for item in combo)
        total_volume = sum(items[item][1] for item in combo)
        unique_combinations.append((combo, total_price, total_volume))

unique_combinations.sort(key=lambda x: x[1], reverse=True)

print(f"\nВсе комбинации с превышением очков, содержащие 'i':")
for i, (combo, price, volume) in enumerate(unique_combinations, 1):
    excess = price - required_points
    
    inventory = [['.' for _ in range(3)] for _ in range(3)]
    row, col = 0, 0
    for item in combo:
        item_volume = items[item][1]
        placed = False
        for r in range(3):
            for c in range(3):
                if (r * 3 + c + item_volume <= 9 and
                    all(inventory[r][min(c+i, 2)] == '.' for i in range(item_volume))): 
                    for v in range(item_volume):
                        cell_pos = r * 3 + c + v
                        inventory[cell_pos // 3][cell_pos % 3] = item
                    placed = True
                    break
            if placed:
                break
    
    print(f"{i}. Комбинация: {combo} - {price} очков, (+{excess})")
    print("   Инвентарь 3x3:")
    for row in inventory:
        print("   " + str(row))
    print()