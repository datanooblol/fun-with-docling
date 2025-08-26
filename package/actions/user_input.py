from . import Shared, Action

class UserInput(Action):
    def run(self, shared:Shared):
        shared.user_input = input("Enter something: ")
        shared.session_input.append(shared.user_input)
        return shared