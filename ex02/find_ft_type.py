def all_thing_is_obj(object: any) -> int:
    v = type(object)
    if v is list:
        print(f"List : {v}")
    elif v is set:
        print(f"Set : {v}")
    elif v is tuple:
        print(f"Tuple : {v}")
    elif v is dict:
        print(f"Dict : {v}")
    elif v is str:
        print(f"{object} is in the kitchen : {v}")
    else:
        print("Type not found")
    return (42)
