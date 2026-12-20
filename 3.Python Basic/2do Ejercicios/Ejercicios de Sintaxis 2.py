print("---Programa de edades---")
name=input("Ingrese su nombre: ")
last_name=input("Ingrese su apellido: ")
age=int(input("ingrese su edad: "))
#age<4 bebe, age<10 niño, age<14 preadolescente, age<18 adolescente, age<30 adulto joven, age<60 adulto, age>=60 adulto mayor
if age<4:
    category="Bebe"
    message="Eres un bebe 👶"
elif age<10:
    category="Niño"
    message="Eres un niño 🧒"
elif age<14:
    category="Preadolescente"
    message="Eres un preadolescente 👦"
elif age<18:
    category="Adolescente"
    message="Eres un adolescente 👨‍🦱"
elif age<30:
    category="Adulto Joven"
    message="Eres un adulto joven 🧑"
elif age<60:
    category="Adulto"
    message="Eres un adulto 👨"
else:
    category="Adulto Mayor"
    message="Eres un adulto mayor 👴"
print(f"{name} {last_name} tu edad es {age}, por eso: {message}")