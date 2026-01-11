#2025 - Present Mike Montulet
from OpenGL.GL import *;

class ShaderLoader:

    def __init__(self, vertex_code, fragment_code):
        self.id = glCreateProgram()
        self._compile_shader(vertex_code, GL_VERTEX_SHADER)
        self._compile_shader(fragment_code, GL_FRAGMENT_SHADER)
        glLinkProgram(self.id)

        if glGetProgramiv(self.id, GL_LINK_STATUS) != GL_TRUE:
            raise RuntimeError(glGetProgramInfoLog(self.id))
        
    def _compile_shader(self, source, shader_type):
        shader = glCreateShader(shader_type)
        glShaderSource(shader, source)
        glCompileShader(shader)

        if glGetShaderiv(shader, GL_COMPILE_STATUS) != GL_TRUE:
            raise RuntimeError(glGetShaderInfoLog(shader))
        glAttachShader(self.id, shader)

    def use(self):
        glUseProgram(self.id)
        