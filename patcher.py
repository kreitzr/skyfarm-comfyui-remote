# /comfyui-remote-execution/patcher.py

# Import the original ComfyUI server and your new manager
import server
from .execution_manager import ExecutionManager

def apply_patch():
    """
    Replaces the original prompt queue and execution logic
    with our new, configurable ExecutionManager.
    """
    print("  - Patching ComfyUI server for remote execution...")

    # 1. Instantiate your manager
    manager = ExecutionManager() # This class decides whether to use Local or Remote runner

    # 2. Store a reference to the original function
    original_queue_prompt = server.PromptServer.instance.queue_prompt

    # 3. Replace the original function with your manager's method
    #    This is the "monkey patch"
    server.PromptServer.instance.queue_prompt = manager.queue_prompt_wrapper

    print("  - Patching complete. Remote execution engine is active.")