# /comfyui-remote-execution/__init__.py

print("### Loading Remote Execution Engine ###")
from . import patcher

# Apply the patch to ComfyUI's core logic
patcher.apply_patch()

# This part is crucial for ComfyUI to recognize this as a valid package
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}