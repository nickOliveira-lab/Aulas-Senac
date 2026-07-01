def celFahren(temp): return ((temp * 1.8) + 32)
def fahrenCel(temp): return ((temp - 32) * 5/9)
def celKelv(temp): return (temp + 273.15)
def kelvCel(temp): return(temp - 273.15)
def estadoAgua(temp):
    if temp <= 0:
        print('Solido')
    elif temp <100:
        print('Liquido')
    else:
        print('Gasoso')