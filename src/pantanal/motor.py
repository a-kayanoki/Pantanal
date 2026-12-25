#a motor will take a list containing all grains
#I need to define a function that will take the motor and do the burn process
#must have. It needs a complementary nozzle class, to determine expansion 
#ratio and exit velocity,

#NOTE TO SELF, REMEMBER TO IMPORT CHAMBER INSTEAD OF DEFINING DIAMETER AND LENGHT HERE!!!!!!!!!!!!

from grain import Bates_Grain
from propellant import KNSB
from nozzle import Nozzle

from math import pi

class Motor():
    def __init__(self, grains, Nozzle, diameter, lenght):
        self.grains = grains #a list containg many grains from the Grain class
        self.diameter = diameter #in mm
        self.lenght = lenght #still mm
        self.Nozzle = Nozzle
        self.internal_volume = 0.25*self.lenght*pi*self.diameter**2
    def number_of_grains(self):
        return len(self.grains)
