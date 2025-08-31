setx = {"green", "blue"}
sety = {"blue", "yellow"}
print("original set elements:")
print(setx)
print(sety)
print("\nIntersection of two said sets:")
setz = setx.intersection(sety)
print(setz)

print("difference")
print(setx.difference(sety))
print("symmetric difference")
print(setx.symmetric_difference(sety))