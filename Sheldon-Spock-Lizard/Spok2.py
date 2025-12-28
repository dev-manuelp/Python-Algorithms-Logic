#!/usr/bin/python3

import random
from enum import IntEnum
from statistics import mode, StatisticsError

# importa elementTree para busqueda mediante xpath en xml
import xml.etree.ElementTree as ET
# pathlib
from pathlib import Path
from collections import Counter





class GameAction(IntEnum):
    Rock = 0
    Paper = 1
    Scissors = 2
    Lizard = 3
    Spock = 4


class GameResult(IntEnum):
    Victory = 0
    Defeat = 1
    Tie = 2


# Ruta absoluta al XML, tomando la carpeta del propio .py
XML_PATH = Path(__file__).with_name("victories.xml")

if not XML_PATH.exists():
    raise FileNotFoundError(f"No se encontró el archivo: {XML_PATH}")

# Con esto se carga las reglas de victoria del .xml
VICTORIES_TREE = ET.parse(XML_PATH)
VICTORIES_ROOT = VICTORIES_TREE.getroot()


NUMBER_RECENT_ACTIONS = 5

# Definición del juego

def assess_game(user_action, computer_action):
    
    if user_action == computer_action:
        print(f"User and computer picked {user_action.name}. Draw game!")
        return GameResult.Tie

    # Nuevo con enlace a xml para determinar las victorias y derrotas
    # Victoria usuario
    xpath_user_wins = f".//victory[@choice='{user_action.name}'][@against='{computer_action.name}']"
    node_user = VICTORIES_ROOT.find(xpath_user_wins)
    if node_user is not None:
        print(node_user.text.strip(), "You won!")
        return GameResult.Victory

    # Derrota usuario/victoria cpu. Toma la inversa del XML
    xpath_cpu_wins = f".//victory[@choice='{computer_action.name}'][@against='{user_action.name}']"
    node_cpu = VICTORIES_ROOT.find(xpath_cpu_wins)
    if node_cpu is not None:
        print(node_cpu.text.strip(), "You lost!")
        return GameResult.Defeat

    # Aviso por si fallase el XML
    print("Rule not found in XML. Treating as draw.")
    return GameResult.Tie




            
def get_computer_action(user_actions_history, game_history):
    # Sin historial de acciones previas, ordenador escoge al azar
    if not user_actions_history or not game_history:
        computer_action = get_random_computer_action()
    # Funcionalidad alternativa = escoge acción que gana a lo elegido con mas frecuencia por el jugador
    else:
        recent = user_actions_history[-NUMBER_RECENT_ACTIONS:]
        try:
            most_frequent_recent_computer_action = mode(recent)
        except StatisticsError:
            counts = Counter(recent)
            top = max(counts.values())
            most_frequent_recent_computer_action = random.choice ([a for a, n in counts.items() if n ==top])

        computer_action = get_winner_action(most_frequent_recent_computer_action)

    print(f"Computer picked {computer_action.name}.")
    
    return computer_action
            

def get_user_action():
    # Posibilidad de escalarlo a mas opciones
    game_choices = [f"{game_action.name}[{game_action.value}]" for game_action in GameAction]
    game_choices_str = ", ".join(game_choices)
    user_selection = int(input(f"\nPick a choice ({game_choices_str}): "))
    user_action = GameAction(user_selection)
       
    return user_action


def get_random_computer_action():
    computer_selection = random.randint(0, len(GameAction) - 1)
    computer_action = GameAction(computer_selection)

    return computer_action


def get_winner_action(game_action):
    xpath = f".//victory[@against='{game_action.name}']"
    nodes = VICTORIES_ROOT.findall(xpath)
    if nodes:
        choice_name = random.choice(nodes).attrib["choice"]
        try:
            return GameAction[choice_name]
        except KeyError:
            raise ValueError(
                f"Choice '{choice_name}' no se ha encontrado en XML ningun GameAction"
                f"{[g.name for g in GameAction]}"
            )

    return get_random_computer_action()


def play_another_round():
        another_round = input("\nAnother round? (y/n): ")
        return another_round.lower() == 'y'
        

def main():
    game_history = []
    user_actions_history = []
    
    while True:
        try:
            user_action = get_user_action()
            user_actions_history.append(user_action)
        except ValueError as e:
            range_str = f"[0, {len(GameAction) - 1}]"
            print(f"Invalid selection. Pick a choice in range {range_str}!")
            continue

        computer_action = get_computer_action(user_actions_history, game_history)
        game_result = assess_game(user_action, computer_action)
        game_history.append(game_result)

        if not play_another_round():
            break
        

if __name__ == "__main__":
    main()


