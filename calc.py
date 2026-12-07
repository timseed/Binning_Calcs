import argparse

parser = argparse.ArgumentParser()
parser.add_argument(
    "-fwhm", type=float, default=5.0, help="FWHM in pixels (default: 5.0)"
)
args = parser.parse_args()

fwhm = args.fwhm
print(f"Using FWHM: {fwhm}")


MIN_PIXEL_MOVE = 3.0
MIN_MOVE_FACTOR = 1.25  # See bold text above
MAX_MOVE_FACTOR = 1.55  # See bold text above

###########################
#
# We need the average FWHM (I use ASTAP's HFD value which is similar)
#
###########################
highest_smallest_fwhm = fwhm  #

###########################
#
# Guide Scope/Camera  values
#
###########################
guide_focal_length = 160  # in mm
guide_pixel_size = 3.95  # in microns
guide_image_scale = (206.2648 * guide_pixel_size) / guide_focal_length
print("======================================")
print(f"Guide system has an Image scale of {guide_image_scale:.2f} arc/secs per pixel")


###########################
#
# Main Scope/Camera values
#
###########################
image_focal_length = 605  # in mm
image_pixel_size = 4.65  # in microns
image_image_scale = (206.2648 * image_pixel_size) / image_focal_length
###########################
#
# No edits needed below here
#
###########################
print(f"Image system has an Image scale of {image_image_scale:.2f} arc/secs per pixel")
print("======================================")
seeing_disk_size = highest_smallest_fwhm / image_image_scale
print(f"Seeing Disk Size is {seeing_disk_size:.2f} Pixels")
print(
    f"So the Star Sizes with FWHM of {highest_smallest_fwhm:.2f} require {seeing_disk_size:.2f} pixels on the imaging camera"
)
print("======================================")
print(f"Min Move Factor is {MIN_MOVE_FACTOR}")
print("We need to move MORE than the Seeing Disk")
print(
    f"Therefore we need to move the Imaging Sensor AT LEAST     {seeing_disk_size * MIN_MOVE_FACTOR:.2f} pixels"
)
print(
    f"Therefore we need to move the Imaging Sensor Up to        {seeing_disk_size * MAX_MOVE_FACTOR:.2f} pixels"
)
print("======================================")
if max(seeing_disk_size * MIN_MOVE_FACTOR, MIN_PIXEL_MOVE) == MIN_PIXEL_MOVE:
    print("Current scope is OVER sampling")
else:
    print("Current scope is UNDER sampling")
print(
    f"Minimum Pixel move is {max(seeing_disk_size * MIN_MOVE_FACTOR, MIN_PIXEL_MOVE):.2f} pixels on the imaging sensor"
)
print(
    f"Maximum Pixel move is {max(seeing_disk_size * MAX_MOVE_FACTOR, MIN_PIXEL_MOVE):.2f} pixels on the imaging sensor"
)
print("========   Guide Sensor    ========")
desired_image_shift = max(seeing_disk_size * MIN_MOVE_FACTOR, MIN_PIXEL_MOVE)
print(f"Desired Shift is {desired_image_shift:.2f} pixels (main camera)")
# Now using the image scales of both cameras we can calculate the amount of movement on the guide scope
guide_pixel_movement = (desired_image_shift * image_image_scale) / guide_image_scale

print(f"The Guide camera needs to move {guide_pixel_movement:.4f} Pixels")
print("It may be best to increase that a little")
