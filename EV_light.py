bl_info = {
    "name": "Lighting",
    "author": "Somjit Purkait",
    "description": "Enhanced lighting controls with proper toggle state feedback",
    "blender": (3, 0, 0),
    "version": (1, 0, 2),
    "location": "3D Viewport > Sidebar > EV Scripts",
    "category": "3D View",
}

import bpy
import bpy.utils.previews

addon_keymaps = {}
_icons = None


# -------------------------------------------------------------------
# Helper function
# -------------------------------------------------------------------
def get_visibility_state(objects, prop):
    """Check if all selected objects have a given visibility property True."""
    valid_objects = [obj for obj in objects if hasattr(obj, prop)]
    if not valid_objects:
        return False
    return all(getattr(obj, prop) for obj in valid_objects)


# -------------------------------------------------------------------
# Panels
# -------------------------------------------------------------------
class SNA_PT_RAY_VISIBILITY(bpy.types.Panel):
    bl_label = "Ray Visibility"
    bl_idname = "SNA_PT_RAY_VISIBILITY"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "EV Scripts"

    def draw(self, context):
        layout = self.layout
        selected_objects = context.selected_objects

        layout.operator("sna.visibility_reset", text="Reset Ray Visibility")

        layout.operator(
            "sna.toggle_camera",
            text="Camera",
            depress=get_visibility_state(selected_objects, "visible_camera"),
        )
        layout.operator(
            "sna.toggle_diffuse",
            text="Diffuse",
            depress=get_visibility_state(selected_objects, "visible_diffuse"),
        )
        layout.operator(
            "sna.toggle_glossy",
            text="Glossy",
            depress=get_visibility_state(selected_objects, "visible_glossy"),
        )
        layout.operator(
            "sna.toggle_transmission",
            text="Transmission",
            depress=get_visibility_state(selected_objects, "visible_transmission"),
        )
        layout.operator(
            "sna.toggle_volume",
            text="Volume Scatter",
            depress=get_visibility_state(selected_objects, "visible_volume_scatter"),
        )
        layout.operator(
            "sna.toggle_shadow",
            text="Shadow",
            depress=get_visibility_state(selected_objects, "visible_shadow"),
        )


class SNA_PT_VISIBILITY(bpy.types.Panel):
    bl_label = "Visibility"
    bl_idname = "SNA_PT_VISIBILITY"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "EV Scripts"

    def draw(self, context):
        layout = self.layout
        selected_objects = context.selected_objects

        state = get_visibility_state(selected_objects, "is_shadow_catcher")
        layout.operator(
            "sna.toggle_shadow_catcher",
            text="Shadow Catcher",
            depress=state,
        )


# -------------------------------------------------------------------
# Operators
# -------------------------------------------------------------------
class SNA_OT_ResetVisibility(bpy.types.Operator):
    bl_idname = "sna.visibility_reset"
    bl_label = "Reset Ray Visibility"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        for obj in context.selected_objects:
            for prop, default in [
                ("visible_camera", True),
                ("visible_diffuse", True),
                ("visible_glossy", True),
                ("visible_transmission", True),
                ("visible_volume_scatter", True),
                ("visible_shadow", True),
                ("is_shadow_catcher", False),
            ]:
                if hasattr(obj, prop):
                    setattr(obj, prop, default)
        return {"FINISHED"}


class SNA_OT_ToggleBase(bpy.types.Operator):
    """Base toggle operator – subclass must define prop_name"""

    bl_options = {"REGISTER", "UNDO"}
    prop_name = ""

    def execute(self, context):
        for obj in context.selected_objects:
            if hasattr(obj, self.prop_name):
                setattr(obj, self.prop_name, not getattr(obj, self.prop_name))
        return {"FINISHED"}


class SNA_OT_ToggleCamera(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_camera"
    bl_label = "Toggle Camera"
    prop_name = "visible_camera"


class SNA_OT_ToggleDiffuse(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_diffuse"
    bl_label = "Toggle Diffuse"
    prop_name = "visible_diffuse"


class SNA_OT_ToggleGlossy(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_glossy"
    bl_label = "Toggle Glossy"
    prop_name = "visible_glossy"


class SNA_OT_ToggleTransmission(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_transmission"
    bl_label = "Toggle Transmission"
    prop_name = "visible_transmission"


class SNA_OT_ToggleVolume(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_volume"
    bl_label = "Toggle Volume Scatter"
    prop_name = "visible_volume_scatter"


class SNA_OT_ToggleShadow(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_shadow"
    bl_label = "Toggle Shadow"
    prop_name = "visible_shadow"


class SNA_OT_ToggleShadowCatcher(SNA_OT_ToggleBase):
    bl_idname = "sna.toggle_shadow_catcher"
    bl_label = "Toggle Shadow Catcher"
    prop_name = "is_shadow_catcher"


# -------------------------------------------------------------------
# Registration
# -------------------------------------------------------------------
classes = (
    SNA_PT_RAY_VISIBILITY,
    SNA_PT_VISIBILITY,
    SNA_OT_ResetVisibility,
    SNA_OT_ToggleCamera,
    SNA_OT_ToggleDiffuse,
    SNA_OT_ToggleGlossy,
    SNA_OT_ToggleTransmission,
    SNA_OT_ToggleVolume,
    SNA_OT_ToggleShadow,
    SNA_OT_ToggleShadowCatcher,
)

def register():
    global _icons
    _icons = bpy.utils.previews.new()
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    global _icons
    bpy.utils.previews.remove(_icons)
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
