from package.flow import get_flow
from package.actions import Shared

if __name__ == "__main__":
    flow = get_flow()
    shared = Shared()
    flow.run(shared=shared)
    print("Flow finished.")
    for session in shared.session_input:
        print(f"Session input: {session}")