def same_by(characteristic, objects):
    if not objects:
        return True

    first = characteristic(objects[0])
    for obj in objects[1:]:
        if characteristic(obj) != first:
            return False
    return True
