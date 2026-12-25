#THIS IS THE FIRST VERSION I MADE FOR A BURN FUNCTION, I DON'T EFFING REMEMBER IF IT WORKS ANYMORE SORRYYY :/

#You may use it as a reference if you want to ig, but like, it is poorly made and should not
#reflect real results all that well (unfortunately)

from math import pi
import scipy.integrate as itg
import numpy as np
import matplotlib.pyplot as plt


from grain import Bates_Grain
from propellant import KNSB
from nozzle import Nozzle
from motor import Motor


#This is the Saint-Robert's burn rate equation. The value of a is an issue however.
#A single value of a doesn't fit neither KSNB or KNDX too well do their
#property of plateau and mesa Burn-rate x Pressure curve. I've imported 
#data from nakka's burnrate test, but the format I've written the data 
#in, to say... Not... very ideal... (see for yourself in propellant.py)
#https://www.nakka-rocketry.net/burnrate.html
#https://www.nakka-rocketry.net/bntest.html


ideal_gas_constant = 8.314462618 #MPa mm^3 K^-1 mol^-1



def burn_rate(a,p,n):
    r = a*p**n
    return r

def C_d(k):
    return k*(2/(k+1))**(0.5*(k+1)/(k-2))


#THIS FUNCTION SUCKS ASS


def grain_burn(motor, P_atm, Temp): #I'd like for the output to be a dataframe :)

    #def regression(P):
    #return knsb_a(P)*P**knsb_n(P)

    def burn_area(R_inner, R_outer, L):
        #This "burn area function" should be a property of the bates grain class, 
        # rather than a property of the grain_burn function
        outer_surface = 2*pi*(R_outer*R_outer-R_inner*R_inner) #both sides
        inner_surface = 2*pi*R_inner*L
        return outer_surface + inner_surface

    def grain_volume(R_inner, R_outer, L):
        #This function should also be a function of the bates grain class
        return L*pi*(R_outer*R_outer-R_inner*R_inner)

    V_chamber = motor.internal_volume
    A_throat = motor.Nozzle.A_throat

    R_outer = []
    R_inner = []
    L_o     = []
    L       = []
    Ab      = []
    dV      = []
    time    = []

    #Initial conditions
    current_R_outer = []
    current_R_inner = []
    current_L       = []
    current_grain_V = []
    grain_status    = []
    k_list          = []
    MM_list         = []
    P_i = P_atm    
    T_i = Temp #Temperature should be propellant burning temperature (this sucks ass IK but IDK how to fix this now)

    for grain in motor.grains: #each grain has now an index from 0 to n-1 where n is the grain number
        current_R_outer.append(grain.D_outer*0.5)
        current_R_inner.append(grain.D_inner*0.5)
        current_L.append(grain.lenght)
        current_grain_V.append(grain_volume(grain.D_inner*0.5,grain.D_outer*0.5,grain.lenght))
        grain_status.append(1)
        R_inner.append([grain.D_inner*0.5])
        L_o.append([grain.lenght])
        L.append(grain.lenght)
        k_list.append(grain.Propellant.k)
        MM_list.append(grain.Propellant.MM)
        Ab.append([])
        dV.append([])
        

#Here we define the main burn loop
#First, we neeed to calculate the burn area for all grains


    
    free_volume = V_chamber - sum(current_grain_V) #this value needs to be checked to be positive
    mass_flow_rate_list = []
    pressure_list = []
    def burn():
        clock = .0 #define the simulation clock
        dt    = 0.0001
        while sum(grain_status) != 0:
            clock += dt
            time.append(clock)
            for grain in range(len(motor.grains)): #Volume regression part
                if current_R_inner>=current_R_outer or current_L[grain]<=0:
                    grain_status[grain] = 0
                    continue
                Ab_i = burn_area(R_inner[grain], R_outer[grain], L[grain])
                Ab[grain].append(Ab_i)
                a_i = motor.grains[grain].Propellant.a_factor(P_i)
                n_i = motor.grains[grain].Propellant.n_factor(P_i)
                r_i = burn_rate(a_i, P_i, n_i)
                current_R_inner[grain] += r_i*dt    #Again, this way to reduce the size of the grain is not very general
                current_L[grain] -= 2*r_i*dt
                dV_i = Ab_i*r_i*dt
                dV[grain].append(dV_i)
                free_volume -= dV_i
                current_grain_V[grain] -= dV_i
                print(free_volume)

                #TODO SEE IF THE EQUATION IS IN TERM OF MASS FLOW OR MOL FLOW BECAUSE F*** ME
                #Ok apparently it is in termos of number of mols, so I need to divide my density
                #by the molecular mass

            for grain in range(len(motor.grains)): #Mass flow flow part
                if current_R_inner>=current_R_outer or current_L[grain]<=0:
                    grain_status[grain] = 0
                    continue
                dn_grain = dV_i*motor.grains[grain].Propellant.density/motor.grains[grain].Propellant.MM
                dn_throat = C_d(k_list[grain])*A_throat*P_i/(np.sqrt(k_list[grain]*ideal_gas_constant*T_i))
                dP = (ideal_gas_constant*T_i/free_volume)*(dn_grain - dn_throat)*dt
                pressure+=dP
                pressure_list.append(pressure)
                mass_flow_rate_list.append(dn_throat*motor.grains[grain].Propellant.MM)
            print(current_R_inner)
            return time, mass_flow_rate_list
    
    burn()
    return time, mass_flow_rate_list


#===========TESTING==========

#
#myKNSB = KNSB(0.95)
#myGrain_1 = Bates_Grain(myKNSB, 20, 50, 80)
#myGrain_2 = Bates_Grain(myKNSB, 20, 50, 80)
#myNozzle = Nozzle(20.4)
#
#grains = [myGrain_1,myGrain_2]
#
#myMotor = Motor(grains, myNozzle, 50, 160)
#
#x_axis, y_axis = grain_burn(myMotor, 4, 1700)
#
