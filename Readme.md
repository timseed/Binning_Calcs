# Dithering Calcs 

After seeing what  I thought was 

  - Noise 
  - Ice 
  - Some Tracking Issue 

I concluded it was *Walking Noise*. 

## Removal process 

I tried several steps to combat this noise. 

  - Re-calibrating my CCD Sensor 
    - Useless but I now know where the High Gain starts 
  - Drying humidity from my sensor 
    - Useless, but I now have a dry sensor
  - Improving the mounts tracking 
    - We are balanced, and pointing in the correct place 
  - Tried different settings on the A.I. noise eliminator 
    - Some improvement but it it still there 
  - Post processing fix 
    - GIMP 
      - RGB Filter, then denoise in Graxpert (Works quite well. Not sure why )
    - SASP 
      - Selective colour/Masks. Also works but it is time consuming 

## Understanding walking noise 

When you 1st get a telescope, you look at the 

  - moon 
  - a few stars 
  - Maybe try and split a double star 
  - Big DSO 
  - fainter DSO's 

Now if you are trying to image these (like I am), then you will be increasingly dependant on the tracking of your camera, and so it is likely you have 

  - Computer Controlled Mount 
  - Guiding Program (KStars, Nina etc)
  - CCD Camera (Cooled, astro modded etc)
  - Guide Scope 
    
You bought/assembled (swore at ?) all these things trying to get your guiding as accurate as possible. In fact you now can guide for 2, 3 minutes without seeing any streaks in the stars (high wind, dogs/children bumping the mount excluded). 

Now when you image a target you take 50,100 maybe more light images at a time. You also take Darks and Flats - but these do not help.

This was the process that brought me to this point ... 

Put simply, as you are tracking so accurately - there is a build up of noise, that when you stack your images - stars building noise into your image. 

# Solution ?

After **EACH** image try and move where the cameras are pointing using the mount by a very small amount. 

Something like this 

  - Take Image 
  - Ask Guide camera to go up 2, and left 2 
    - Guide camera now "talks to the controlling software"
      - We are slewing .... please wait 
      - We are finished slewing .. I will restart guiding again 
      - lets guiding settle 
      - settled, we are guiding Imaging
      - Ok we can carry on 
    - Controlling software tells Imaging camera 
      - New image please 

The important item to understand is that the movement should be **random**. 


This is **dithering** - to act nervously or indecisively. It is not **binning**, just another part of the astro advanced english test.

# How much to move ? 


We really need to move the main (imaging) camera a specific amount, however as you could be using a separate guide camera, with a separate guide telescope there are 2 different *image scales* to consider. 

Your massive C11 - with super small pixel Camera, is controlled by a small (cheap?) guide scope and guide camera. Put simply .... 1 pixel on the guide camera can be 4-5 pixels on the main imaging camera. 

We need to calculate what this ratio is, and .... depending on the size of the stars, adjust the amount of movement (dither).

This math is not difficult.

## So all software packages do this ?

I believe all of the current packages will offer dithering. 

## Is setting it up the same on all software packages ?

No, each developer has thought of the best way to do this. Some using more thought than others. 

# How to run the code 

You need python .... nothing else but you need 3 extract python modules 

    pip install -r requirements.txt 

It is run like this 

    python calc.py 

If you know the fwhm value (Pixinsight I believe tells you this value. Or you estimate it using another piece of software then)

    python calc.py -fwhm 4.2

This will run with the fwhm value of 4.


## Estimate the FHWM  

The code is called  **get_fwhm.py**, and it is run using 

    python get_fwhm.py -fits <Fits File to estimate on> 

This will give you an estimate of the FWHM of stars in your image. 


