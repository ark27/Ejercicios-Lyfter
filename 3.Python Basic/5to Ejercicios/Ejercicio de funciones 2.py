outside_var = 10

def scope_experiment():
    inside_var = 20
    return inside_var

#print (f"variable adentro es: {inside_var}") #no la imprime porque llama desde afuera una variable local
print (f"la variable adentro es: {scope_experiment()}")

print(f"outside_var es: {outside_var}")

def global_var_change():
    global outside_var 
    outside_var = 15
    return outside_var

global_var_change()
print(f"ahora outside_var es: {outside_var}")