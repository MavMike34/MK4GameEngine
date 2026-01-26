import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Engine.Window import Window
from Engine.Mesh import Mesh
from Engine.OBJLoader import OBJLoader
from Engine.ShaderLoader import ShaderLoader
from Engine.Texture import Texture
from Engine.Camera import Camera
from Engine.Animation import Animation
from Engine.Collisions import Collider2D
from Engine.Gravity import Gravity
from OpenGL.GL import *
from Engine.Entities.Character import Character
from Engine.CharacterLoader import CharacterLoader
import glm
import glfw

import numpy as np

#A function for loading and reading shader files.
def load_shader(path):
    with open(path, 'r') as file:
        return file.read()
    
#This function organizes loading all things needed before starting the window up.
# def load_all_characters():

def main():

    #Set this bool for testing game features
    is_debugging = True

    window = Window(1920, 1080, "Mortal Kombat 4")

    elder_god_map_model = OBJLoader.load_model("Assets/ElderGodsMap.obj")

    vertex_shader = load_shader("Assets/Shaders/VertexShader.glsl")
    pixel_shader = load_shader("Assets/Shaders/PixelShader.glsl")

    c_vertex_shader = load_shader("Assets/Shaders/ColliderVertexShader.glsl")
    c_pixel_shader = load_shader("Assets/Shaders/ColliderPixelShader.glsl")

    anim_json = "Assets/animations.json"

    shader = ShaderLoader(vertex_shader, pixel_shader)
    collider_shader = ShaderLoader(c_vertex_shader, c_pixel_shader)

    #TEMPORARY TEST CODE
    #Load Textures
    scorp_texture = Texture("Assets/Scorpion_Texture.png")

    #Load Map 
    elder_god_texture = Texture("Assets\ElderGodsTexture512.png")
    elder_god_map = Mesh(np.array(elder_god_map_model, dtype = np.float32), elder_god_texture)


    standing_collider = Collider2D([-1, 0], [1, 4.8])
    test_collider_array = [standing_collider]

    character_loader = CharacterLoader(anim_json)
    #To mirror the character, flip the sign of the z scale.
    test_character = character_loader.create_character("Scorpion", (0,0,0), (0,90,0), (0.25, 0.25, 0.25), shader, scorp_texture, test_collider_array)
    #test_character = Character(test_anim_array, shader, test_collider_array,glm.vec3(0,0,0), glm.vec3(0,45,0), glm.vec3(0.25, 0.25, 0.25))

    camera = Camera(60, glm.vec3(0.0, 0, 2.0), glm.vec3(0.0, 0.0,0.0), glm.vec3(0.0, 1.0, 0.0))
    gravity = Gravity(-9.81)
    
    previous_time = glfw.get_time()

    while not window.should_close():
        
        current_time = glfw.get_time()
        delta_time = current_time - previous_time
        previous_time = current_time

        window.poll_events()
        
        window.clear()

        elder_god_map.scale = [5, 1, 5]
        elder_god_map.position.y = -1

        gravity.apply_gravity(test_character, delta_time, -1.0)

        #Test Movement TODO: Remove this.
        
        if glfw.get_key(window.window, glfw.KEY_W) == glfw.PRESS and glfw.get_key(window.window, glfw.KEY_A) == glfw.PRESS and test_character.is_grounded:
            test_character.velocity = glm.vec3(-2,5,0)
            test_character.is_grounded = False
        elif glfw.get_key(window.window, glfw.KEY_W) == glfw.PRESS and glfw.get_key(window.window, glfw.KEY_D) == glfw.PRESS and test_character.is_grounded:
            test_character.velocity = glm.vec3(2,5,0)
            test_character.is_grounded = False
        elif glfw.get_key(window.window, glfw.KEY_W) == glfw.PRESS and test_character.is_grounded:
            test_character.velocity = glm.vec3(0,5,0)
            test_character.is_grounded = False
            #print(test_character.position.y)
        if glfw.get_key(window.window, glfw.KEY_A) == glfw.PRESS and test_character.is_grounded:
            test_character.position.x -= 2 * delta_time
            test_character.change_anim_state(1)
        if glfw.get_key(window.window, glfw.KEY_D) == glfw.PRESS and test_character.is_grounded:
            test_character.position.x += 2 * delta_time
            test_character.change_anim_state(1)

        #No movement left or right == idle animation.
        if(glfw.get_key(window.window, glfw.KEY_D) != glfw.PRESS and glfw.get_key(window.window, glfw.KEY_A) != glfw.PRESS):
            test_character.change_anim_state(0)

        #Camera Controls
        if glfw.get_key(window.window, glfw.KEY_UP) == glfw.PRESS:
            camera.position.z -= 10 * delta_time
            camera.target.z -= 10 * delta_time
        if glfw.get_key(window.window, glfw.KEY_DOWN) == glfw.PRESS:
            camera.position.z += 10 * delta_time
            camera.target.z += 10 * delta_time
        if glfw.get_key(window.window, glfw.KEY_LEFT) == glfw.PRESS:
            camera.position.x -= 10 * delta_time
            camera.target.x -= 10 * delta_time
        if glfw.get_key(window.window, glfw.KEY_RIGHT) == glfw.PRESS:
            camera.position.x += 10 * delta_time
            camera.target.x += 10 * delta_time

        test_character.update_all_meshes()
        test_character.update_all_colliders()
        test_character.current_anim.play_anim(delta_time)

        shader.use()

        view = camera.get_view_matrix()
        projection = camera.get_projection_matrix(1920/1080)

        view_location = glGetUniformLocation(shader.id, "view")
        glUniformMatrix4fv(view_location, 1, GL_FALSE, glm.value_ptr(view))

        projection_location = glGetUniformLocation(shader.id, "projection")
        glUniformMatrix4fv(projection_location, 1, GL_FALSE, glm.value_ptr(projection))

        #Draw Objects
        elder_god_map.draw(shader)
        test_character.draw_current_anim_frame()

        #Draw colliders if debugging mode is ON.
        if is_debugging:
            glDisable(GL_DEPTH_TEST)
            collider_shader.use()

            view_location = glGetUniformLocation(collider_shader.id, "view")
            glUniformMatrix4fv(view_location, 1, GL_FALSE, glm.value_ptr(view))

            projection_location = glGetUniformLocation(collider_shader.id, "projection")
            glUniformMatrix4fv(projection_location, 1, GL_FALSE, glm.value_ptr(projection))

            test_character.colliders[0].draw_collider(collider_shader)

            glEnable(GL_DEPTH_TEST)

        window.swap_buffers()

    #Add destroy methods for everything created here.

    window.terminate()

if __name__ == "__main__":
    main()