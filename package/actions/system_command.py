from . import Shared, Action

class SystemCommand(Action):
    def logic(self, user_input:str) -> str:
        if user_input.startswith("/exit"):
            return "exit"
        return "continue"
    
    def run(self, shared:Shared):
        self.next_action = self.logic(shared.user_input.lower())
        return shared