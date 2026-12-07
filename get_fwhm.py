import numpy as np
from astropy.io import fits
from astropy.stats import sigma_clipped_stats

from photutils.detection import DAOStarFinder
from photutils.background import Background2D, MedianBackground
from photutils.psf import fit_fwhm
import argparse

"""
expected use 

python get_fwhm.py  -fits test.fits
"""


parser = argparse.ArgumentParser()
parser.add_argument("-fits", type=str, required=True, help="Fits file to process")
args = parser.parse_args()

filename = args.fits


with fits.open(filename) as hdul:
    image = np.asarray(hdul[0].data, dtype=float)


# If the image has extra dimensions, select the 2D science image first.
if image.ndim != 2:
    raise ValueError(f"Expected a 2D image; got shape {image.shape}")

# Estimate and subtract the sky background.
bkg = Background2D(image, box_size=50, filter_size=3, bkg_estimator=MedianBackground())
data = image - bkg.background

# Find candidate stars. Tune fwhm and threshold_sigma for your image.
mean, median, std = sigma_clipped_stats(data, sigma=3.0)
finder = DAOStarFinder(fwhm=3.0, threshold=5.0 * std)
sources = finder(data - median)

if sources is None or len(sources) == 0:
    print("No stars detected; try adjusting the detection threshold.")
else:
    positions = list(zip(sources["xcentroid"], sources["ycentroid"]))

    # Fit a Gaussian PSF around each detected position; results are in pixels.
    widths = fit_fwhm(data, xypos=positions, fit_shape=9 if False else 9)

good = widths[np.isfinite(widths)]
print(f"Estimaged FWHM in {filename}")
if good.size:
    print(f"Median FWHM = {np.median(good):.2f} pixels")
else:
    print("Unable to calculate FHWM")
