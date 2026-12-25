 Welcome to Pantanal 0.0.1!

This is Pantanal, Antares Foguetemodelismo's (attempt) at making a general motor sizing software!

> The primary goal of man is survival: food, shelter and other basic necessities...
A second aim of man is to build things that run very HOT and very LOUD and move really, really FAST

This README file is stil a work in progress... so is everything else...

![Title](images/engine_cross_section.png)

Image from Sutton

## But what is this library's purpose???

Pantanal is used for calculating (as of now) analytically the parameters to be used for rocket motor dimensioning.
You may think of it as a Nakka spreadsheet, but with more control over what you are doing.

# User Guide

Here's a brief user manual that may help to use this software.

The flowchart for this library is as follows:

![Title](images/Pantanal_flowchart.jpg)

## Propellant class

The propellant class contains information regarding all of the propellant's classes, such as density, k factor, etc, the Saint-Robert's burn rate coefficients (a and p). KNSB propellant is defined as:

    from propellant import KNSB

    relative density = 0.95
    myPropellant(KNSB(relative_density))


### Burn rate

Burn rate depends of the Saint-Robert's burn rate, in the form r = ap^n, however a and n are determined experimentally for mesa and plateau behavior propellants as they vary as a function of pressure (such as KNSB and KNDX, respectivelly), so we need to import data regarding how these values vary with pressure and temperature. Burn rate is currently stored in th Propellant class.

![Title](images/burn_rate.png)


To get the a and n factor of preassure P use

    P = 3.0   #Pantanal uses MPa as the standard pressure unit

    print(myPropellant.a_factor(P))
    print(myPropellant.n_factor(P))


## Nozzle class

W.I.P, will be used to define nozzle geometry so that it can be used as input for the motor class

## Motor class

This is the class used to define the parameters of the rocket motor, such as the internal lenght, diameter, and the number of grains


## What resources are you using to make this?

I'm basing this code in a bunch of different sources, they may be found below

### General Motor Theory
- Rocket Propulsion Elements, Sutton (From nozzle theory to solid propellant burn rate)

### Isentropic Flow Equations

Prior knowledge of basic thermodynamics is useful

- [Isentropic Flow, NASA](https://www.grc.nasa.gov/www/k-12/airplane/isentrop.html)
- [Isentropic Flow Equation Derivations, NASA](https://www.grc.nasa.gov/www/k-12/airplane/isndrv.html)
- [Entropy of a Gas, NASA](https://www.grc.nasa.gov/www/k-12/airplane/entropy.html)
- [Mass Flow Choking, NASA](https://www.grc.nasa.gov/www/k-12/airplane/mflchk.html)

### Burn Rate

- [SRM Burn Rate, Nakka](https://www.nakka-rocketry.net/burnrate.html)
- [Burn rate Experiments, Nakka](https://www.nakka-rocketry.net/bntest.html)
- [Internal Ballistic Modeling of a Solid Rocket Motor
by Analytical Burnback Analysis](https://doi.org/10.2514/1.A34065)
- [Solid Rocket Motor Internal Ballistics Simulation
Using Three-Dimensional Grain Burnback](10.2514/1.22971) 

### Nozzle Contour Drawing

- [Design of Rocket Engine Nozzle Using Method of Characteristics, Tarnacha et. al](https://www.ijraset.com/research-paper/rocket-engine-nozzle-using-method-of-characteristics)
