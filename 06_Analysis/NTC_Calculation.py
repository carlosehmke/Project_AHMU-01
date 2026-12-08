# NTC canculation using Beta Equation
import math

R0 = 10000 # Resistência nominal à 25C 
T0 = 298.15 # 25 C em Kelvin
B = 3950 # Beta do Thermistor

T = float(input("Digite a temperatura em Celsius que está sendo computada "))
Tk = T + 273.15 #Convert C in Kelvins
const = B*((1/Tk)-(1/T0))
R = R0*math.pow(math.e, const)

print("A resistência é ", R)
