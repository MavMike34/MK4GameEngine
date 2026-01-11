#2025-Present Mike Montulet
#Animation is an array of OBJ's.
from Engine.OBJLoader import OBJLoader
from Engine.Mesh import Mesh
import numpy as np

class Animation:
    def __init__(self, frame_array, frame_length, can_loop, anim_speed, anim_length, texture):
        self.frame_array = frame_array
        self.frame_length = frame_length
        self.current_frame = 0
        self.current_frame_time = 0
        self.can_loop = can_loop
        self.anim_speed = anim_speed
        self.anim_length = anim_length
        self.texture = texture

    def play_anim(self, delta_time):
        self.current_frame_time += delta_time

        if self.current_frame_time >= self.frame_length * 1/self.anim_speed:

            #If animation loops
            if self.can_loop:
                if self.current_frame == self.anim_length - 1:
                    self.current_frame = 0
                    self.current_frame_time = 0
                else:
                    self.current_frame += 1
                    self.current_frame_time = 0
            else:
                if self.current_frame != self.anim_length - 1:
                    self.current_frame += 1
                    self.current_frame_time = 0

    def get_current_frame(self):
        return self.frame_array[self.current_frame]