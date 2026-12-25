#This class exists to hold all chamber properties

class Chamber():
    def __init__(self, lenght, diameter, wall_thickness=None):
        self.lenght = lenght
        self.diameter = diameter
        self.wall_thickness = wall_thickness if wall_thickness is not None else 0
