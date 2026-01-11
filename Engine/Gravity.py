#2025 - Present Mike Montulet
import glm

class Gravity:
    def __init__(self, gravity):
        self.gravity = gravity

    def apply_gravity(self, object, delta_time, floor_pos):

        object.velocity.y += self.gravity * delta_time
        object.position += object.velocity * delta_time

        if object.position.y <= floor_pos:
            object.position.y = floor_pos
            object.velocity = glm.vec3(0,0,0)
            object.is_grounded = True

        