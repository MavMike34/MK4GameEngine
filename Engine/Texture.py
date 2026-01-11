from PIL import Image
from OpenGL.GL import *

class Texture:

    def __init__(self, path):
        self.id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, self.id)

        image = Image.open(path).transpose(Image.FLIP_TOP_BOTTOM)
        image_data = image.convert("RGBA").tobytes()

        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, image.width, image.height, 0, GL_RGBA, GL_UNSIGNED_BYTE, image_data)
        glGenerateMipmap(GL_TEXTURE_2D)

        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

        def use(self):
            glBindTexture(GL_TEXTURE_2D, self.id)

