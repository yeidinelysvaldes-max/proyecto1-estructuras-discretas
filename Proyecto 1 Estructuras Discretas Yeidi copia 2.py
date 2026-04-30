print("Bienvenido al programa para convertir números entre bases")
num=input("Ingrese cualquier numero:")
num=num.upper()
print("El numero igresado fue:",num)

#Detectar si el numero ingresado es de base binario

es_binario=True
for c in num:
    if c !="0" and c !="1":
        es_binario= False 
    
if es_binario:
      print("El numero ingreado es binario")
else:
 print("El numero ingresado no es binario")
    
#Detectar si el numero ingresado es de base octal  
 
es_octal=True
for c in num:
    if c <"0" or c > "7":
        es_octal=False
if es_octal: 
 print("El numero ingresado es octal")
else:
 print("El número ingresado no es octal") 
    
#Detectar si el número ingresado es decimal

es_decimal=True
for c in num:
    if c <"0" or c > "9":
       es_decimal=False
if es_decimal:
    print("El número ingresado es decimal")
else:
    print("El número ingresado no es decimal")
    
#Detectar si el número ingresado es hexadecimal

es_hexadecimal=True
for c in num:
    if not (("0"<=c <="9")or("A"<=c<="F")):
        es_hexadecimal=False
if es_hexadecimal:
    print("El numero ingresado es hexadecimal")
else:
 print("El número ingresado no es hexadecimal") 
   
 # guardar laas bases que si cumplen
 
bases_posibles=[]
if es_binario:
    bases_posibles.append(2)
if es_octal:
    bases_posibles.append(8)
if es_decimal:
    bases_posibles.append(10)
if es_hexadecimal:
    bases_posibles.append(16)
    
    
if len(bases_posibles)==0:
 print("El número es inválido") 
elif len(bases_posibles)==1:
   base_final=bases_posibles[0]
   print("La base correspondiente al número ingresado es:",base_final)
else:
    print("El número puede pertenecer a varias bases",bases_posibles)
base_final=int(input("Para mayor certeza seleccione la base del número ingresado:"))
if base_final not in bases_posibles:
    print("Base no válida")
  # mostrar los equivalentes
  
decimal=int(num,base_final)
binario=bin(decimal)[2:]
octal=oct(decimal)[2:] 
hexadecimal=hex(decimal)[2:]

print("A continuación los equivalentes del número que fue ingresado:")
print("Binario",binario)
print("Decimal",decimal)
print("Octal",octal) 
print("Hexadecimal",hexadecimal)
   
   
   