from colorama import Fore, Style, init
init(autoreset=True)

def mostrar_pantalla_medio_pago():
    print("\n" + Fore.YELLOW + Style.BRIGHT + "================== MÓDULO DE MEDIO DE PAGO ==================")
    print(Fore.YELLOW + "\n""-------------------------------------------------------------")
    print("\n"f"{Fore.GREEN} Seleccione su medio de pago:""\n")
    print(f"{Fore.CYAN} 1. Efectivo")
    print(f"{Fore.CYAN} 2. NEQUI")
    print(f"{Fore.CYAN} 3. Transferencia""\n")

    opcion = input(f"{Fore.YELLOW}Ingrese el número de su opción: {Fore.WHITE}")
    if opcion == "1":
        print(f"{Fore.GREEN}Has seleccionado: Efectivo")
    elif opcion == "2":
        print(f"{Fore.GREEN}Has seleccionado: NEQUI")
    elif opcion == "3":
        print(f"{Fore.GREEN}Has seleccionado: Transferencia")
    else:
        print(f"{Fore.RED}Opción no válida. Por favor, selecciona una opción del 1 al 3.")
    
    return opcion

#mostrar_pantalla_medio_pago()
