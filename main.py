import json
from time import sleep


def print_question(q_dict: dict[str, str]) -> None:
    '''
    Accepts question dictionary containing keys: 'round', 
    'questions ('a', 'b', 'c', 'd')' (may be 2, 3, or 4 characters in length),
    and 'correct'. Prints the question and options for 'a', 'b', 'c', and 'd'
    when present.
    '''
    
    question_text = q_dict['q']
    question_number = q_dict['round']
    print(f"\nQuestion {question_number}: {question_text}")
    for option in ['a', 'b', 'c', 'd']:
        if option in q_dict:
            sleep(1)
            print(f"{option}: {q_dict[option]}")
    print("\n")
    return None


def place_money(money: int, options: list[str]) -> dict[str, int]:
    '''
    Accepts user's total money as intiger and list of option strings (e.g. 'a', 'b', 'c', 'd')
    then allocates money as dicitonary value to options as dictionary keys as per user input, 
    returning dictionary.
    '''

    trapdoor_dict = {}
    if len(options) > 2:
        for option in options[:-1]:
            money_allocated = int(input(f"How much money would you like to put on {option}? (£{money} remaining!): "))
            trapdoor_dict.update({option: money_allocated})
            print(f"£{money_allocated} placed on {option}!")
            money -= money_allocated
        trapdoor_dict.update({options[-1]: money})
        print(f"Remainder of money (£{money}) placed on {options[-1]}!")
        return trapdoor_dict
    else:
        while True:
            selected_option = input(f"Which option would you like to place your money on? (enter '{options[0]}' or '{options[1]}'): ")
            if selected_option.lower() == options[0].lower():
                trapdoor_dict.update({options[0]: money})
                print(f"£{money} placed on {options[0]}!")
                return trapdoor_dict
            elif selected_option.lower() == options[1].lower():
                trapdoor_dict.update({options[1]: money})
                print(f"£{money} placed on {options[1]}!")
                return trapdoor_dict
            else:
                print(f"Please enter a valid option! (enter '{options[0]}' or '{options[1]}'): ")


def play_question(money: int, q_dict: dict[str, str]) -> int:
    '''
    Accepts user's total money as intiger and dictionary of question
    strings with answer strings. Prints correct answer and informs 
    player how much money they lost. Returns intiger money remaining.
    '''
    
    print_question(q_dict)
    options = []
    for option in ['a', 'b', 'c', 'd']:
        if option in q_dict:
            options.append(option)
    trapdoor_dict = place_money(money, options)

    correct_answer = q_dict['correct']
    money_kept = trapdoor_dict[correct_answer]
    money_lost = money - money_kept

    print(
        f"The correct answer was '{correct_answer}'!\n"
        f"You kept £{money_kept}, but lost £{money_lost}!"
    )
    return money_kept


def play_game(q_list: list[dict[str, str]]) -> int:
    '''
    Accepts a list of dictionaries with string keys and string values
    containing question information (e.g. 'a', 'b', 'c', 'c', 'correct', 
    'round) as keys and optional answers as values. Returns an intiger
    of final money won by player.
    '''
    
    money = 1_000_000
    for q_dict in q_list:
        play_question(money, q_dict)
    return money



if __name__ == "__main__":
    
    with open("data/questions.json", "r") as file:
        q_list = json.load(file)
        play_game(q_list)