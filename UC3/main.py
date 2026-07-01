import FuncaoConversoresTemperatura

print('''====== Conversor de temperatura======
1. Celsius > Fahrenheit
2. Fahrenheint > Ceulsius
3. Celsius > Kelvin
4. Kelvin > Celsius''')

opcao = int(input("Qual conversão você deseja fazer? "))

if opcao == 1:
    temp = float(input('Digite a temperatuta em Celsius: '))
    print(f'{temp} C° convertido para Fahrenheint', FuncaoConversoresTemperatura.celFahren(temp))
    print(FuncaoConversoresTemperatura.estadoAgua(temp))
elif opcao == 2:
    temp = float(input('Digite a temperatuta em Fahrenhein: '))
    print(f'{temp} C° convertido para Fahrenheint', FuncaoConversoresTemperatura.fahrenCel(temp)) 
elif opcao == 3:
    temp = float(input('Digite a temperatuta em Celsius: '))
    print(f'{temp} C° convertido para Fahrenheint', FuncaoConversoresTemperatura.celKelv(temp))
elif opcao == 4:
    temp = float(input('Digite a temperatuta em Kelvin: '))
    print(f'{temp} C° convertido para Fahrenheint', FuncaoConversoresTemperatura.kelvCel(temp))
else:
    print('Opção inválida')