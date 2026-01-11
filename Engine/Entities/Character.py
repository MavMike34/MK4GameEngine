#2025-Present Mike Montulet
import glm

class Character:
    def __init__(self, animations, shader, colliders, init_pos, init_rot, init_scale):
        self.animations = animations
        self.position = glm.vec3(init_pos)
        self.rotation = glm.vec3(init_rot)
        self.scale = glm.vec3(init_scale)
        self.shader = shader
        self.init_anim = animations[0]
        self.current_anim = self.init_anim
        self.colliders = colliders
        self.is_grounded = False
        self.velocity = glm.vec3(0,0,0)

    #Possibly throw error if anim_num is out of index.
    def change_anim_state(self, anim_num):
        self.current_anim = self.animations[anim_num]

    def update_all_meshes(self):
        for anim in self.animations:
            for mesh in anim.frame_array:
                mesh.set_transformations(self.position, self.rotation, self.scale)

    def update_all_colliders(self):
        for collider in self.colliders:
            collider.set_transformations(self.position, self.scale)

    def draw_current_anim_frame(self):
        self.current_anim.get_current_frame().draw(self.shader)