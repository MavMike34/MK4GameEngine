#2025 - Present Mike Montulet
import json
from Engine.OBJLoader import OBJLoader
from Engine.Animation import Animation
from Engine.Mesh import Mesh
from Engine.Entities.Character import Character
from pathlib import Path
import numpy as np
import glm

class CharacterLoader:
    def __init__(self, json_file):
        self.json_file = json_file

    def create_character(self, char_name, start_pos, start_rot, start_scale, shader, texture, collider_array):

        #Read json file of animations.
        with open(self.json_file, "r") as j:
            anim_data = json.load(j)

        anim_array = []

        print("Loading Models")

        #For each animation for a specific character
        for current_anim in anim_data[char_name]:

            frame_array = []
            char_obj_array = []
            
            frames = current_anim["Frames"]
            anim_name = current_anim["Animation_Name"]

            for i in range(frames):
                np_path = Path("Assets") / anim_name / f"{anim_name}_{i}.npy"
                obj_path = Path("Assets") / anim_name / f"{anim_name}_{i}.obj"
                create_npy = Path("Assets") / anim_name / f"{anim_name}_{i}"

                if not np_path.exists():
                    char_load_obj = OBJLoader.load_model(obj_path)
                    np.save(create_npy, char_load_obj)
                
                char_obj_array.append(np.load(np_path))
            
            #By this point you will have a fully populated array.
            print("Finished Loading Models")

            #For each obj data frame in the array
            for current_obj in char_obj_array:
                current_mesh = Mesh(current_obj, texture)
                frame_array.append(current_mesh)

            #Once all frames are added to the array, create an Animation object.
            current_animation = Animation(frame_array, current_anim["Frame_Length"], current_anim["Can_Loop"], current_anim["Speed"], frames, texture)
            # print(current_anim["Speed"])
            # print(current_anim["Frame_Length"])
            anim_array.append(current_animation) #Populate anim_array with the Animation object.

        #By this point, all animations should be loaded. Character is ready to be created.
        return Character(anim_array, shader, collider_array,glm.vec3(start_pos), glm.vec3(start_rot), glm.vec3(start_scale))

    
    # def create_anim(self, texture):


