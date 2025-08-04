```mermaid
classDiagram
    package "soil_science" {
        class physics {
            <<module>>
            +bulk_density(particle_density, porosity)
            +soil_temperature_profile(initial_temp, time_steps, delta_t, delta_z, thermal_diffusivity)
        }

        class hydrology {
            <<module>>
            +soil_water_retention_vg(pressure_head, theta_r, theta_s, alpha, n)
            +green_ampt_infiltration(hydraulic_conductivity, wetting_front_suction, initial_moisture_deficit, cumulative_infiltration)
            +penman_monteith_et(net_radiation, air_temp, vapor_pressure_deficit, aerodynamic_resistance, surface_resistance)
            +soil_moisture_balance(precip, et_ref, awc, initial_soil_moisture)
        }

        class biogeochemistry {
            <<module>>
            +soil_respiration(base_respiration_rate, soil_temp, q10, ref_temp)
            +nitrogen_mineralization(soil_organic_carbon, soil_temp, soil_moisture, c_n_ratio)
            +soil_carbon_decomposition(soil_organic_carbon, soil_temp, soil_moisture, base_decay_rate)
        }

        class erosion {
            <<module>>
            +soil_erosion_usle(r_factor, k_factor, ls_factor, c_factor, p_factor)
        }
    }

    package "External Dependencies" {
        class numpy
        class scipy
        class rasterio
    }

    physics ..> numpy
    physics ..> scipy

    hydrology ..> numpy

    biogeochemistry ..> numpy

    erosion ..> numpy
    erosion ..> rasterio
```

**Instructions for generating the diagram:**

1.  Copy the content of the mermaid block above.
2.  Go to the [Mermaid Live Editor](https://mermaid.live).
3.  Paste the code into the editor.
4.  Click the "Download" button to save the diagram as a PNG or SVG file.
5.  Please name the downloaded file `uml_diagram.svg` or `uml_diagram.png` and add it to the repository. I will then embed it in the README.
