def union(set_a, set_b):
    result = []
    for elements in set_a:
        if elements not in result:
            result += [elements]
    for elements in set_b:
        if elements not in result:
            result += [elements]

    return result

def cartesian(set_a, set_b):
    result = []
    for element_a in set_a:
        for element_b in set_b:
            result += [(element_a, element_b)]
    return result

def get_input(set_name):
    custom_set = []
    while True:
        element = input(f"Set {set_name}: ")
        if element == "":
            break
        is_duplicate = False
        for item in custom_set:
            if item == element:
                is_duplicate = True
        if not is_duplicate:
            custom_set += [element]
    return custom_set

print("Print your set by one")
A = get_input("A")
B = get_input("B")

print("Your set")
print(f"A: {A}")
print(f"B: {B}")

while True:
    print("\nSelect mode:")
    print("1. Find unit product (A U B)")
    print("2. Find cartesian product (A x B)")
    print("3. Write new sets")
    print("0. Exit")
    
    choice = input("Your choice (0-3): ")
    
    if choice == "0":
        break

    elif choice == "1":
        union_result = union(A, B)
        print("Result unit:")
        print(union_result)
        
    elif choice == "2":
        cartesian_result = cartesian(A, B)
        print("Result cartesian product:")
        print(cartesian_result)
        
    elif choice == "3":
        A = get_input("A")
        B = get_input("B")
        print("Updated sets:")
        print("A =", A)
        print("B =", B)

    elif choice == "4":
        print("muchayu kotyat")
        
    else:
        print("Input error")