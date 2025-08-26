from broflow import Flow, Start, End
from .actions.user_input import UserInput
from .actions.system_command import SystemCommand

def get_flow():
    start_action = Start(message="Starting the flow...")
    end_action = End(message="Ending the flow...")
    input_action = UserInput()
    command_action = SystemCommand()

    start_action >> input_action >> command_action
    command_action -"exit">> end_action
    command_action -"continue">> input_action

    return Flow(start_action=start_action, name="Main")