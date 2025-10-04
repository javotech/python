# 1. Create a list of 10 delivery routes, each represented as a string
delivery_routes = [
    "North-East Express",
    "South-Central Corridor",
    "Western Coastal Route",
    "Northern Plains Delivery",
    "Eastern Seaboard Line",
    "Midwest Distribution",
    "Southern Border Route",
    "North-West Passage",
    "Central Valley Circuit",
    "Great Lakes Loop"
]

print("1. Original Delivery Routes List:")
for i, route in enumerate(delivery_routes, 1):
    print(f"   {i}. {route}")
print(f"Total routes: {len(delivery_routes)}\n")

# 2. Append a new route and remove a discontinued one
# Append new route
delivery_routes.append("Mountain Region Route")
print("2. After appending 'Mountain Region Route':")
print(f"   Routes: {delivery_routes}")

# Remove a discontinued route (let's remove "Southern Border Route")
if "Southern Border Route" in delivery_routes:
    delivery_routes.remove("Southern Border Route")
    print("After removing 'Southern Border Route':")
    print(f"   Routes: {delivery_routes}")
    print(f"Total routes now: {len(delivery_routes)}\n")

# 3. Sort the list alphabetically and reverse it
# Sort alphabetically
delivery_routes.sort()
print("3. Sorted alphabetically:")
for i, route in enumerate(delivery_routes, 1):
    print(f"   {i}. {route}")

# Reverse the list
delivery_routes.reverse()
print("\nReversed list:")
for i, route in enumerate(delivery_routes, 1):
    print(f"   {i}. {route}")
print()

# 4. Count how many routes start with the letter "N"
routes_starting_with_N = [route for route in delivery_routes if route.startswith('N')]
count_N_routes = len(routes_starting_with_N)

print("4. Routes starting with 'N':")
for route in routes_starting_with_N:
    print(f"   - {route}")
print(f"Total routes starting with 'N': {count_N_routes}\n")

# 5. Use list comprehension to create a new list of routes longer than 10 characters
long_routes = [route for route in delivery_routes if len(route) > 10]

print("5. Routes longer than 10 characters:")
for i, route in enumerate(long_routes, 1):
    print(f"   {i}. {route} (Length: {len(route)})")
print(f"Total routes longer than 10 characters: {len(long_routes)}")

# Additional: Show the final state of the main list
print(f"\nFinal list state (after all operations):")
print(delivery_routes)