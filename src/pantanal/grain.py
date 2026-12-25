#from propellant import KNSB

class Bates_Grain:
    def __init__(self, Propellant, D_outer, D_inner, lenght):
        self.Propellant = Propellant
        self.D_outer = D_outer
        self.D_inner = D_inner
        self.lenght  = lenght
    
    def density(self):
        return self.Propellant.density
    #get propellant properties from propellant class

#        self.outer_inhibited = outer_inhibited
#        self.core_geometry = core_geometry
#    def Burn_area_i(self):
#        if self.core_geometry == "Bates":
#            if self.outer_inhibited == False:
#                return 
#            #gotta finish this...
