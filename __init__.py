bl_info = {
    "name": "Lighting",
    "author": "Somjit Purkait",
    "version": (1, 0, 2),
    "blender": (3, 0, 0),
    "location": "3D Viewport > Sidebar > EV Scripts",
    "description": "Enhanced lighting controls with proper toggle state feedback",
    "category": "3D View",
}

from . import EV_light

def register():
    EV_light.register()

def unregister():
    EV_light.unregister()
