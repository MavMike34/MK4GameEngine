import glm

class Camera:
    def __init__(self, fov, position, target, up):
        self.fov = fov
        self.position = glm.vec3(position)
        self.target = glm.vec3(target)
        self.up = glm.vec3(up)

    def get_view_matrix(self):
        return glm.lookAt(self.position, self.target, self.up)
    
    def get_projection_matrix(self, aspect_ratio):
        return glm.perspective(glm.radians(self.fov), aspect_ratio, 0.1, 100.0)