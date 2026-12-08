position = ["primero", "segundo", "tercero", "cuarto", "quinto", "sexto", "ultimo"]
print(position)
position.append(position[0])
position.pop(0)
position.insert(0,position[len(position)-2])
position.pop(len(position)-2)
print(position)