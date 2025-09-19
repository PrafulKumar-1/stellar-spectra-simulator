
import numpy as np
import matplotlib.pyplot as plt

def simulate_stellar_spectrum(wavelength, temperature, velocity_broadening, line_centers, line_strengths):
    """
    Simulates a simplified stellar spectrum with absorption lines.

    Args:
        wavelength (np.ndarray): Wavelength values (in Angstroms).
        temperature (float): Stellar temperature (in Kelvin).
        velocity_broadening (float): Velocity broadening parameter (km/s).
        line_centers (np.ndarray): Wavelengths of absorption line centers (in Angstroms).
        line_strengths (np.ndarray): Strengths of absorption lines (arbitrary units).

    Returns:
        np.ndarray: Simulated spectrum (flux values).
    """

    # Continuum (simplified blackbody)
    continuum = np.ones_like(wavelength) # Simplified: flat continuum

    # Absorption lines (Gaussian profiles)
    spectrum = continuum.copy()
    for center, strength in zip(line_centers, line_strengths):
        sigma = center * velocity_broadening / 299792.458  # Doppler broadening
        absorption = strength * np.exp(-0.5 * ((wavelength - center) / sigma)**2)
        spectrum -= absorption

    return spectrum

if __name__ == '__main__':
    # Define parameters
    wavelength = np.linspace(4000, 7000, 1000)  # Wavelength range (Angstroms)
    temperature = 5778  # Solar temperature (Kelvin)
    velocity_broadening = 30.0  # Velocity broadening (km/s)

    # Define absorption lines (example)
    line_centers = np.array([4340.47, 4861.33, 6562.80])  # H-beta, H-alpha
    line_strengths = np.array([0.2, 0.3, 0.5])

    # Simulate the spectrum
    spectrum = simulate_stellar_spectrum(wavelength, temperature, velocity_broadening, line_centers, line_strengths)

    # Plot the spectrum
    plt.figure(figsize=(10, 6))
    plt.plot(wavelength, spectrum)
    plt.xlabel("Wavelength (Angstroms)")
    plt.ylabel("Flux (Arbitrary Units)")
    plt.title("Simulated Stellar Spectrum")
    plt.grid(True)
    plt.xlim(wavelength.min(), wavelength.max())
    plt.ylim(0, 1.2) # Adjust y limits for better visualization
    plt.tight_layout()
    plt.savefig("simulated_spectrum.png") # Save the figure to a file
    plt.show()