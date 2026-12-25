#KNSB 65/35 O/F properties:
#Contains the KNSB class, that defines the propeties of KNSB
#KNSB density ideal: 1.841 g/cm3
#KNSB density cast : 1.82  g/cm3
#Effective molecular weight of exhaust products: 39.9 g/mol

#to call the a and n factor you need to call myPropellant.a_factor(P),
# where P is your pressure 

class KNSB:
    def __init__(self, relative_density):
        KNSB_d = .001841 #g/mm³ ideal density
        self.relative_density = relative_density #relative density is
        self.density = relative_density*KNSB_d
        self.k = 1.137 #ratio of specific heats    
        self.MM = 39.9 #g/mol

    def a_factor(self, p): #mm/sec MPa 
        if p < 0.101:
            raise ValueError("Pressure must be at least above 0.101 MPa (1 atm)")
        if p > 10.67:
            print("Pressure outside of plotted data, results may become unrealistic")
            return 9.653
        if 0.101 <= p < 0.807:
            return 10.71
        if 0.807 <= p < 1.5:
            return 8.763
        if 1.5 <= p < 3.79:
            return 7.852
        if 3.79 <= p < 7.03:
            return 3.907
        if 7.03 <= p <= 10.67:
            return 9.653

    def n_factor(self, p): #mm/sec MPa 
        if p < 0.101:
            raise ValueError("Pressure must be at least above 0.101 MPa (1 atm)")
        if p > 10.67:
            print("Pressure outside of plotted data, results may become unrealistic")
            return 0.064
        if 0.101 <= p < 0.807:
            return 0.625
        if 0.807 <= p < 1.5:
            return -0.314
        if 1.5 <= p < 3.79:
            return -0.013
        if 3.79 <= p < 7.03:
            return 0.535
        if 7.03 <= p <= 10.67:
            return 0.064    