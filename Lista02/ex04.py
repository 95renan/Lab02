#04 - Peça ao usuário uma temperatura em graus Celsius e converta para Fahrenheit. A fórmula é: °F = (°C × 9/5) + 32

celsius = float(input("Informe a temperatura em º Celsius: "))

faren = (celsius * (9/5)) +32

print(f"A temperatura em Farenheit é: {faren}")