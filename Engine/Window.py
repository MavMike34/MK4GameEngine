#2025-Present Mike Montulet
import glfw
from OpenGL.GL import *

class Window:
    def __init__(self, width, height, title):
        #Initialize GLFW
        if not glfw.init():
            raise Exception("Initialize GLFW Failed")
        
        #Initalize Window
        self.window = glfw.create_window(width, height, title, None, None)
        
        if not self.window:
            glfw.terminate()
            raise Exception("Initalize Window Failed")
        
        glfw.make_context_current(self.window)
        glEnable(GL_DEPTH_TEST)

    def should_close(self):
        return glfw.window_should_close(self.window)
    
    def swap_buffers(self):
        glfw.swap_buffers(self.window)

    def poll_events(self):
        glfw.poll_events()

    def clear(self):
        glClearColor(0.2, 0.3, 0.3, 1.0)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    def terminate(self):
        glfw.terminate()
