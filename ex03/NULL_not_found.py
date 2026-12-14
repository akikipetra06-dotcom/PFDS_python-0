def NULL_not_found(object: any) -> int:
    o_type = type(object)
    if object is None:
        print(f"Nothing: {object} {o_type}")
    elif o_type is float and object != object:
        print(f"Cheese: {object} {o_type}")
    elif o_type is int and object == 0:
        print(f"Zero: {object} {o_type}")
    elif o_type is str and object == "":
        print(f"Empty: {object} {o_type}")
    elif o_type is bool and object is False:
        print(f"Fake: {object} {o_type}")
    else:
        print("Type not Found")
        return 1

    return (0)
