#2025 - Present Mike Montulet
from OpenGL.GL import *
import numpy as np
import glm

#Standard Collider is a 2D box.
class Collider2D:
    def __init__(self, min_corner, max_corner):
        self.min_corner = glm.vec2(*min_corner) # "*" unpacks the min_corner as 2 separate variables.
        self.max_corner = glm.vec2(*max_corner)

        self.position = glm.vec2(0,0)
        self.scale = glm.vec2(1,1)
        self.trans_min = min_corner
        self.trans_max = max_corner

    def set_transformations(self, position, scale):
        self.position = glm.vec2(position)
        self.scale = glm.vec2(scale)

    def get_world_space_corners(self):

        self.trans_min = self.position + self.min_corner * self.scale
        self.trans_max = self.position + self.max_corner * self.scale

        #There are 4 Corners in a square.
        return [
            glm.vec2(self.trans_min.x, self.trans_min.y),
            glm.vec2(self.trans_max.x, self.trans_min.y),
            glm.vec2(self.trans_max.x, self.trans_max.y),
            glm.vec2(self.trans_min.x, self.trans_max.y)
        ]
    
    def draw_collider(self, shader):
        corners = self.get_world_space_corners()

        vertices = np.array([
            corners[0].x, corners[0].y,
            corners[1].x, corners[1].y,
            corners[2].x, corners[2].y,
            corners[3].x, corners[3].y
        ], dtype=np.float32)

        vao = glGenVertexArrays(1)
        vbo = glGenBuffers(1)

        glBindVertexArray(vao)
        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

        # transform_location = glGetAttribLocation(shader.id, "transform")
        # glEnableVertexAttribArray(transform_location)
        glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 8, ctypes.c_void_p(0)) #8 is 2 coords for 4 bytes each.
        glEnableVertexAttribArray(0)

        glUseProgram(shader.id)
        glBindVertexArray(vao)
        glDrawArrays(GL_LINE_LOOP, 0, len(corners)) #Draws the collider
        glBindVertexArray(0) #Unbinds vao



