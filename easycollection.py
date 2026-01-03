bl_info = {
    "name": "Mag's Easy Collection Tool",
    "author": "Gemini",
    "version": (1, 1, 0),
    "blender": (5, 0, 0),
    "location": "Window",
    "description": "Use number keys (1-9, 0) to switch collections. Use Shift to add to visible and Ctrl to hide.",
    "warning": "",
    "doc_url": "",
    "category": "Scene",
}

import bpy

class WM_OT_set_active_collection_by_index(bpy.types.Operator):
    """Sets the active collection and manages viewport visibility based on modifier keys."""
    bl_idname = "wm.set_active_collection_by_index"
    bl_label = "Set Active Collection by Index"
    bl_options = {'REGISTER', 'UNDO'}

    index: bpy.props.IntProperty(
        name="Index",
        description="The index of the collection to make active (1-10)",
        default=1,
        min=1,
        max=10
    )

    add: bpy.props.BoolProperty(
        name="Add to Visible",
        description="If true, ensures the collection is visible without affecting others",
        default=False
    )

    def invoke(self, context, event):
        # Check actual keyboard state instead of relying on potentially sticky properties
        self.add = event.shift
        return self.execute(context)

    def execute(self, context):
        if not context.view_layer:
            self.report({'WARNING'}, "No active view layer")
            return {'CANCELLED'}

        root_layer_collection = context.view_layer.layer_collection
        top_level_collections = root_layer_collection.children

        if not top_level_collections:
            self.report({'INFO'}, "No collections in the scene")
            return {'CANCELLED'}

        collection_index_to_set = self.index - 1
        
        if not (0 <= collection_index_to_set < len(top_level_collections)):
            self.report({'WARNING'}, f"Collection at index {self.index} does not exist.")
            return {'CANCELLED'}
            
        collection_to_affect = top_level_collections[collection_index_to_set]

        # Always set the last-clicked collection as active in the outliner
        context.view_layer.active_layer_collection = collection_to_affect

        # --- Logic for visibility ---

        # Case 1: Shift key is pressed (Additive/Toggle)
        # Toggles the target collection's visibility without affecting others.
        if self.add:
            collection_to_affect.hide_viewport = not collection_to_affect.hide_viewport
            state = "hidden" if collection_to_affect.hide_viewport else "visible"
            self.report({'INFO'}, f"Collection '{collection_to_affect.name}' is now {state}")
        
        # Case 2: No modifier key is pressed (Exclusive)
        # Hides all other collections and makes only the target collection visible.
        else:
            for i, lc in enumerate(top_level_collections):
                # Hide a collection if its index is not the one we want to see.
                lc.hide_viewport = (i != collection_index_to_set)
            self.report({'INFO'}, f"Showing only collection: '{collection_to_affect.name}'")
        
        return {'FINISHED'}

# List to store keymap items for proper registration and unregistration
addon_keymaps = []

def register():
    bpy.utils.register_class(WM_OT_set_active_collection_by_index)
    
    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon
    if not kc:
        return

    km = kc.keymaps.new(name='Window', space_type='EMPTY')

    # Mapping number row keys '1' through '9' and '0' for 10
    key_map = [
        ('ONE', 1), ('TWO', 2), ('THREE', 3), ('FOUR', 4), ('FIVE', 5),
        ('SIX', 6), ('SEVEN', 7), ('EIGHT', 8), ('NINE', 9), ('ZERO', 10)
    ]

    for key_str, index in key_map:
        # Keypress WITHOUT modifier (exclusive visibility)
        kmi = km.keymap_items.new(
            WM_OT_set_active_collection_by_index.bl_idname,
            type=key_str,
            value='PRESS',
            shift=False,
            ctrl=False
        )
        kmi.properties.index = index
        addon_keymaps.append((km, kmi))

        # Keypress WITH Shift (additive visibility)
        kmi_shift = km.keymap_items.new(
            WM_OT_set_active_collection_by_index.bl_idname,
            type=key_str,
            value='PRESS',
            shift=True
        )
        kmi_shift.properties.index = index
        kmi_shift.properties.add = True
        addon_keymaps.append((km, kmi_shift))

def unregister():
    # Unregister keymaps
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()
    
    # Unregister the operator class
    bpy.utils.unregister_class(WM_OT_set_active_collection_by_index)

# This allows the script to be run directly in Blender's text editor
if __name__ == "__main__":
    try:
        unregister()
    except Exception:
        pass
    register()
