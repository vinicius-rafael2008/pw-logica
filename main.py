num1 =float(input("primeiro número:"))
operacao = input("operacão (+, -,*,/):")
num2 = float(input("Segundo Número: "))

match operacao:
    case "+":
        print(f"resultado:{num1 + num2}")
    case "-":
        print(f"Resultado:{num1 - num2}")
    case "*":
        print(f"Resultado:{num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"Resultado:{num1 / num2}")
        else:
            print("Erro: divisão por zero!")
    case _:
        print("Operação invalida!")

        
