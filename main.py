import time
import random
from domain.models import SensorReading, CommunicationStatus
from core.monitor import SpaceMissionMonitor
from ui.console import ConsoleUI, Colors

def run_continuous_simulation(monitor: SpaceMissionMonitor) -> None:
    """
    Executes a continuous simulation of sensor readings.
    """
    ConsoleUI.display_message(f"\n{Colors.BOLD}=== INICIANDO SIMULAÇÃO CONTÍNUA ===", Colors.RED)
    ConsoleUI.display_message("Pressione 'Ctrl+C' para interromper e voltar ao menu.")
    time.sleep(2)
    
    try:
        cycle = 1
        while True:
            ConsoleUI.display_message(f"\n--- Ciclo de Simulação {cycle} ---", Colors.CYAN)
            
            # Random data generation
            temperature = round(random.uniform(20.0, 110.0), 2)
            energy = round(random.uniform(5.0, 100.0), 2)
            comm_val = random.choices([1, 0], weights=[0.8, 0.2])[0]
            communication = CommunicationStatus.ACTIVE if comm_val == 1 else CommunicationStatus.INACTIVE
            
            reading = SensorReading(
                temperature=temperature,
                energy=energy,
                communication=communication
            )
            
            # Model & UI interaction
            monitor.add_reading(reading)
            ConsoleUI.display_status(reading)
            
            # Business Rules & Analysis
            alerts = monitor.analyze_reading(reading)
            ConsoleUI.display_analysis_results(alerts)
            
            time.sleep(3)
            cycle += 1
            
    except KeyboardInterrupt:
        ConsoleUI.display_message("\nSimulação interrompida pelo usuário.", Colors.YELLOW)


def main():
    """
    Entry point of the Space Mission Monitor application.
    Orchestrates the interactions between the UI and the Business Logic.
    """
    monitor = SpaceMissionMonitor()
    
    ConsoleUI.display_header()
    
    while True:
        option = ConsoleUI.display_menu()
        
        if option == '1':
            reading = ConsoleUI.get_user_input()
            if reading:
                monitor.add_reading(reading)
                ConsoleUI.display_message("Dados inseridos com sucesso!", Colors.GREEN)
                
        elif option == '2':
            reading = monitor.get_last_reading()
            ConsoleUI.display_status(reading)
                
        elif option == '3':
            reading = monitor.get_last_reading()
            if not reading:
                ConsoleUI.display_message("Nenhum dado para analisar. Insira os dados primeiro.", Colors.YELLOW)
            else:
                alerts = monitor.analyze_reading(reading)
                ConsoleUI.display_analysis_results(alerts)
                
        elif option == '4':
            history = monitor.get_history()
            ConsoleUI.display_history(history)
            
        elif option == '5':
            ConsoleUI.loading_animation("Encerrando sistemas de monitoramento", repetitions=2, delay=0.4)
            ConsoleUI.display_message("Sistema finalizado. Boa viagem estelar!", Colors.GREEN)
            break
            
        elif option == '99':
            run_continuous_simulation(monitor)
            
        else:
            ConsoleUI.display_message("Opção inválida! Tente novamente.", Colors.RED)

if __name__ == "__main__":
    main()
