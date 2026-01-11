
from OpenGL.GL import *;
import glm
import numpy as np

class Mesh:
    def __init__(self, vbo_data, texture):
        self.vao = glGenVertexArrays(1)
        self.vbo = glGenBuffers(1)
        self.texture = texture

        glBindVertexArray(self.vao)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, vbo_data.nbytes, vbo_data, GL_STATIC_DRAW)
        
        #Vertex has 3 position + 2 tex + 3 normal floats * 4 bytes per float
        stride = 32
        
        #Set Position
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(0))
        glEnableVertexAttribArray(0)

        #Set Tex_Coords
        glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(12)) #12 = 3 Position floats * 4 bytes per float.
        glEnableVertexAttribArray(1)

        #Set Normals
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(20)) #20 = 3 Pos + 2 Tex floats * 4 bytes per float.
        glEnableVertexAttribArray(2)

        self.vertex_count = int(len(vbo_data) / 8) #8 is how many floats per each vertex (3 pos, 2 tex, 3 normal)

        self.position = glm.vec3(0,0,0)
        self.rotation = glm.vec3(0,0,0)
        self.scale = glm.vec3(1,1,1)

    def set_transformations(self, position, rotation, scale):
        self.position = glm.vec3(position)
        self.rotation = glm.vec3(rotation)
        self.scale = glm.vec3(scale)


    def draw(self, shader):
        glBindVertexArray(self.vao)

        model = glm.mat4(1.0)
        model = glm.translate(model, self.position)
        model = glm.rotate(model, glm.radians(self.rotation.x), glm.vec3(1,0,0))
        model = glm.rotate(model, glm.radians(self.rotation.y), glm.vec3(0,1,0))
        model = glm.rotate(model, glm.radians(self.rotation.z), glm.vec3(0,0,1))
        model = glm.scale(model, self.scale)

        transform_location = glGetUniformLocation(shader.id, "transform")
        glUniformMatrix4fv(transform_location, 1, GL_FALSE, glm.value_ptr(model))

        glBindTexture(GL_TEXTURE_2D, self.texture.id)
        glDrawArrays(GL_TRIANGLES, 0, self.vertex_count)


    def destroy(self):
        glDeleteVertexArrays(1, [self.vao])
        glDeleteBuffers(1, [self.vbo])
        glDeleteTextures(1, [self.texture])