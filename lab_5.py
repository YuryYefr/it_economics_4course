# Дані базового проекту (SomeOldApp)
oldapp_sizes = {
    'Database': 2000,         # рядки коду
    'User Interface': 5000,
    'Business Logic': 3000
}
oldapp_effort = 12  # людино-місяців

# Множники для нового проекту (BestOfDaBestNewApp)
multipliers = {
    'Database': 1.2,          # база даних трохи більша
    'User Interface': 1.5,    # UI значно більший
    'Business Logic': 1.3     # бізнес-логіка трохи складніша
}

# Розрахунок розміру нового проекту
newapp_sizes = {k: oldapp_sizes[k] * multipliers[k] for k in oldapp_sizes}
total_old_size = sum(oldapp_sizes.values())
total_new_size = sum(newapp_sizes.values())

# Співвідношення розмірів
size_ratio = total_new_size / total_old_size

# Оцінка обсягу робіт для NewApp
newapp_effort = oldapp_effort * size_ratio

# Вивід результатів
print("Розмір BestOfDaBestNewApp (LOC) по підсистемах:")
for subsystem, size in newapp_sizes.items():
    print(f"{subsystem}: {size:.0f} LOC")

print(f"\nЗагальний розмір проекту NewApp: {total_new_size:.0f} LOC")
print(f"Співвідношення розмірів: {size_ratio:.2f}")
print(f"Оцінка обсягу робіт: {newapp_effort:.0f} людино-місяців")
