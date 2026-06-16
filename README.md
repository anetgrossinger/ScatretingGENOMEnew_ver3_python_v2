# Scattering GENOME - Electromagnetic Field Calculator

This repository contains MATLAB code for calculating electromagnetic fields using GENOME (Generalized Normal Mode Expansion) and Mie theory for spherical scatterers.

## Quick Start

### Prerequisites
- MATLAB R2020b or later
- The repository should be in your MATLAB path

### Running Functions
Use the provided shell script to run MATLAB functions from the terminal:

```bash
./run_matlab.sh <path> <function_name> <parameters...>
```

## Core Functions

### 1. saveData - Field Data Generation

The `saveData` function generates and saves electromagnetic field data for various scenarios.

#### Function Signature
```matlab
saveData(len, flag, toCreateSphr, accL, accN, lambda, permittivity, radius, range)
```

#### Parameters
- **len**: Grid resolution (default: 81)
- **flag**: Field type identifier
  - `'PW'` - Plane Wave
  - `'PS'` - Point Source
  - `'MD'` - Magnetic Dipole
  - `'GRN'` - Green's Function
  - `'MIEPW'` - Mie Theory Plane Wave
  - `'MIEPS'` - Mie Theory Point Source
- **toCreateSphr**: Whether to create new sphere data (1) or load existing (0)
- **accL**: Maximum angular momentum quantum number l (default: 25)
- **accN**: Maximum radial quantum number n (default: 15)
- **lambda**: Wavelength in same units as radius
- **permittivity**: Relative permittivity of the sphere
- **radius**: Sphere radius in same units as lambda
- **range**: Calculation area range [min, max] (default: [-2*radius, 2*radius])

#### Examples

**Generate plane wave data:**
```bash
./run_matlab.sh scripts saveData 100 'PW' 1 12 20 633 1.5 5e-8
```
This creates:
- Grid resolution: 100
- Plane wave excitation
- New sphere data
- maxL = 12, maxN = 20
- Wavelength: 633 nm
- Sphere permittivity: 1.5
- Sphere radius: 5×10⁻⁸ m

**Generate point source data:**
```bash
./run_matlab.sh scripts saveData 81 'PS' 1 15 10 500 2.25 1e-7
```

**Generate Mie theory data:**
```bash
./run_matlab.sh scripts saveData 100 'MIEPW' 1 20 25 400 3.24 2e-8
```
- The data new field details are saved in scripts/data/mat.
- The name includes serial number (I remember that I use it when I had many experiments and I saved the last exp number in a file)

### 2. displayFieldData - Field Visualization

The `displayFieldData` function loads and displays the saved field data.

#### Function Signature
```matlab
[Ex, Ey, Ez, sphr, range] = displayFieldData(name, serialNum, mode, maxL, maxN, toPlot, toSave, maxPlotValue)
```

#### Parameters
- **name**: Field data type identifier
  - `'GENPW'` - GENOME Plane Wave
  - `'GENPS'` - GENOME Point Source
  - `'MIEPW'` - Mie Theory Plane Wave
  - `'MIEPS'` - Mie Theory Point Source
  - `'GENGRN'` - GENOME Green's Function
  - `'PLN'` - Incident Plane Wave
- **serialNum**: Serial number used in saveData (e.g., 100)
- **mode**: Field component
  - `'Re'` - Real part
  - `'Im'` - Imaginary part
  - `'Abs'` - Absolute value (both real and imaginary)
- **maxL**: Maximum l value (should match saveData)
- **maxN**: Maximum n value (should match saveData)
- **toPlot**: Plot results (1) or not (0)
- **toSave**: Save plots (1) or not (0)
- **maxPlotValue**: Maximum value for color scaling (optional)

#### Examples

**Display plane wave data (real part):**
```bash
./run_matlab.sh fields displayFieldData 'GENPW' 100 'Re' 12 20 1 1
```

**Display point source data (imaginary part):**
```bash
./run_matlab.sh fields displayFieldData 'GENPS' 100 'Im' 12 20 1 1
```

**Display Mie theory comparison:**
```bash
./run_matlab.sh fields displayFieldData 'MIEPW' 100 'Re' 12 20 1 1
```

**Load data without plotting:**
```bash
./run_matlab.sh fields displayFieldData 'GENPW' 100 'Re' 12 20 0 0
```

## Workflow Examples

### Complete Workflow: Plane Wave Scattering

1. **Generate field data:**
```bash
./run_matlab.sh justSphereCode saveData 100 'PW' 1 12 20 633 1.5 5e-8
```

2. **Display real part:**
```bash
./run_matlab.sh fields displayFieldData 'GENPW' 100 'Re' 12 20 1 1
```

3. **Display imaginary part:**
```bash
./run_matlab.sh fields displayFieldData 'GENPW' 100 'Im' 12 20 1 1
```

4. **Display absolute value:**
```bash
./run_matlab.sh fields displayFieldData 'GENPW' 100 'Abs' 12 20 1 1
```

### Complete Workflow: Point Source Scattering

1. **Generate field data:**
```bash
./run_matlab.sh justSphereCode saveData 81 'PS' 1 15 10 500 2.25 1e-7
```

2. **Display results:**
```bash
./run_matlab.sh fields displayFieldData 'GENPS' 100 'Re' 15 10 1 1
```

## Data Storage

Field data is automatically saved in:
- `scripts/data/mat/` - Main data files
- `scripts/data/sphrs/` - Spheres data
- `figures/` - Generated plots and figures

- I think the field which is desplayed is the scattered field that does not include the incident field
- I think the amplitude of the PW is 1, if you can use maxPlotValue to see smaller values.
- It is possible to save and show only few modes or even one mode.  

File naming convention:
```
{field_type}_{n_spheres}sphrs_{Real/Imag}{serialNum}.mat
```

## Tips and Best Practices

1. **Parameter Consistency**: Ensure `maxL` and `maxN` in `displayFieldData` match those used in `saveData`
2. **Serial Numbers**: Use unique serial numbers for different parameter sets
3. **Grid Resolution**: Higher resolution (larger `len`) provides better accuracy but requires more memory
4. **Wavelength Units**: Keep wavelength and radius in the same units
5. **Memory Management**: Large grids may require significant memory; monitor MATLAB's memory usage

## Troubleshooting

- **"Function not found"**: Ensure the repository is in your MATLAB path
- **"File not found"**: Check that `saveData` was run successfully before `displayFieldData`
- **Memory errors**: Reduce grid resolution (`len`) or maximum quantum numbers
- **Plot issues**: Verify `toPlot` and `toSave` parameters are set correctly

## Advanced Usage

### Custom Field Types
You can modify the `saveData` function to add new field types by extending the flag handling.

### Batch Processing
Create scripts to run multiple parameter combinations:

```bash
#!/bin/bash
for lambda in 400 500 600 700; do
    ./run_matlab.sh justSphereCode saveData 100 'PW' 1 12 20 $lambda 1.5 5e-8
    ./run_matlab.sh fields displayFieldData 'GENPW' 100 'Re' 12 20 1 1
done
```

## File Structure

- `justSphereCode/` - Core calculation functions
- `fields/` - Field display and visualization
- `scripts/` - Data generation and processing
- `data/` - Material properties and saved data
- `figures/` - Generated plots and results
- I added code for Mie scattering and point source and more so if you need something fill free to ask me.
- Make sure you run the code from inside the project folder and you have all the paths you need (scripts and fields)

## License

See LICENSE file for details.
