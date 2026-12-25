#This class should contain all information regarding nozzle properties.
#It needs to be attached to a chamber.

from math import pi

class Nozzle:
    def __init__(self, D_throat):
        self.D_throat = D_throat
        self.A_throat = 0.25*pi*D_throat**2