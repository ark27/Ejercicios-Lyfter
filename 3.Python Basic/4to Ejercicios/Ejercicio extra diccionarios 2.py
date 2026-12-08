employees = [
    {"name": "Carlos", "email": "carlos@empresa.com", "department": "Ventas"},
    {"name": "Ana", "email": "ana@empresa.com", "department": "TI"},
    {"name": "Luis", "email": "luis@empresa.com", "department": "Ventas"},
    {"name": "Sofia", "email": "sofia@empresa.com", "department": "RRHH"},
    {"name": "Daniel", "email": "daniel@empresa.com", "department": "Calidad"},
    {"name": "Juan", "email": "juan@empresa.com", "department": "TI"},
    {"name": "Kimberly", "email": "kimberly@empresa.com", "department": "Calidad"},
    {"name": "Trazy", "email": "trazy@empresa.com", "department": "RRHH"},
    {"name": "Nidia", "email": "nidia@empresa.com"},
    {"name": "Fabiola", "email": "fabiola@empresa.com"}
    
]
depart_dict = {}

for employee in employees:
    dept_name = employee.get("department","Unknown")
    if dept_name not in depart_dict:
        depart_dict[dept_name] = [{"name":employee.get("name"),"email":employee.get("email")}]
    else:
        depart_dict[dept_name].append({"name":employee.get("name"),"email":employee.get("email")})

print(depart_dict)

