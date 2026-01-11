import numpy as np

class OBJLoader:

    @staticmethod
    def load_model(path):
        vertices = []
        tex_coords = []
        normals = []
        faces = []

        #Open file based on its path
        with open(path, 'r') as f:
            for line in f:
                #Get the vertices
                if line.startswith('v '):
                    #Format and append the vertex to the array
                    vertices.append(list(map(float, line.strip().split()[1:])))
                #Get the texture coords
                elif line.startswith('vt '):
                    #Format and append the texture coord to the array
                    tex_coords.append(list(map(float, line.strip().split()[1:])))
                #Get the normals
                elif line.startswith('vn '):
                    #Format and append the normal to the array
                    normals.append(list(map(float, line.strip().split()[1:])))
                #Get the faces
                elif line.startswith('f '):
                    #Each face consists of ././. format
                    #TODO: Make this account for every type of OBJ format.
                    face = []
                    
                    for vertex in line.strip().split()[1:]:
                        result = vertex.split("/")
                        #Need -1 here to convert OBJ 1's to python 0's.
                        face.append((int(result[0])-1, int(result[1])-1, int(result[2]) -1))
                    #Format and append the faces to the array
                    faces.append(face)     

            #Set up VBOs
            vbo_data = []
            for face in faces:
                for vertex in face:
                    vbo_data.extend(vertices[vertex[0]])
                    vbo_data.extend(tex_coords[vertex[1]])
                    vbo_data.extend(normals[vertex[2]])

            #Return VBO Array
            return np.array(vbo_data, dtype=np.float32)