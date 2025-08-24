def my_function():
    class Petroleum:
        # <calculating porosity>
        def porosity(self):
            pore_volume = float(input('enter pore volume:'))
            bulk_volume = float(input('enter bulk volume:'))
            porosity = pore_volume / bulk_volume
            print(f"porosity={porosity}")
            # <calculating gas formation volume factor>

        def gas_formation_volume_factor(self):
            compressibility_factor = float(input('enter compressibility factor:'))
            temperature = int(input('enter reservoir temperature:'))
            pressure = int(input('enter reservoir pressure:'))
            gas_formation_volume_factor = 0.0283 * (compressibility_factor * temperature) / pressure
            print(f'gas_formation_volume_factor={gas_formation_volume_factor}')

        # <apparent molecular mass of a compound containing the first two paraffins>
        def apparent_molecular_mass(self):
            mole_fraction_of_c1 = float(input('enter mole fraction of c1:'))
            mole_fraction_of_c2 = float(input('enter mole fraction of c2:'))
            molecular_mass_of_c1 = float(input('enter molecular mass of c1:'))
            molecular_mass_of_c2 = float(input('enter molecular mass of c2:'))
            apparent_molecular_weight = (mole_fraction_of_c1 * molecular_mass_of_c1) + (
                        mole_fraction_of_c2 * molecular_mass_of_c2)
            print(f"  apparent_molecular_weight={apparent_molecular_weight}")
            # <calculating bottom hole pressure>

        def bottom_hole_pressure(self):
            mud_weight = int(input('enter mud weight:'))
            true_vertical_depth = int(input('enter true vertical depth:'))
            bottom_hole_pressure = 0.052 * mud_weight * true_vertical_depth
            print(f'bottom_hole_pressure={bottom_hole_pressure}')
            # <calculating specific gravity>

        def specific_gravity(self):
            density_of_liquid = float(input('enter density of liquid:'))
            density_of_water = float(input('enter density of water:'))
            specific_gravity = density_of_liquid / density_of_water
            print(f'specific gravity={specific_gravity}')
            # <calculating  degree API)

        def degree_API(self):
            specific_gravity = float(input('enter specific gravity:'))
            degree_API = (141.5 / specific_gravity) - 131.5
            print(f'degree_API={degree_API}')

    Petrophysics = Petroleum()
    Petrophysics.porosity()

    resevoir_fluid = Petroleum()
    resevoir_fluid.gas_formation_volume_factor()

    reservoir_fluid = Petroleum()
    reservoir_fluid.apparent_molecular_mass()

    drilling = Petroleum()
    drilling.bottom_hole_pressure()

    reservoir_fluid = Petroleum()
    reservoir_fluid.specific_gravity()

    reservoir_fluids = Petroleum()
    reservoir_fluids.degree_API()
my_function()