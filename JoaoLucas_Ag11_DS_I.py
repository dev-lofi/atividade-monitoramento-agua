import colorama
from colorama import Fore, Style

# Inicializa o colorama para garantir funcionamento em diferentes sistemas (Windows/Linux/Mac)
colorama.init()

def definir_cor_nivel(indice):
    """
    Função que associa o nível à mensagem e à cor correspondente.
    """
    # Lista conforme solicitado na tabela da atividade
    mensagens = [
        "Nível 1: Muito baixo (crítico)",
        "Nível 2: Baixo",
        "Nível 3: Médio",
        "Nível 4: Alto",
        "Nível 5: Muito alto (alerta)"
    ]
    
    cores = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE]

    # Exibe a mensagem com a cor e restaura o padrão do terminal
    print(f"{cores[indice]}{mensagens[indice]}{Style.RESET_ALL}")

# Simulação do monitoramento conforme orientação
def monitorar_reservatorio():
    print("--- MONITORAMENTO DE RESERVATÓRIO ---")
    
    # Percorrendo a lista de níveis (0 a 4)
    for i in range(5):
        definir_cor_nivel(i)

if __name__ == "__main__":
    monitorar_reservatorio()