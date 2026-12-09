# Data-Sonification-of-Asteroids-as-a-Granular-Synthesizer
All data retreived from- https://cneos.jpl.nasa.gov/ca/


This is a composition that is sonifying isolated velocity and brightness magnitude of an astronomical object that is categorized as 'close approach'.
(Orbits near the Earth) The reason I chose to sonify this data is because I had actually done a mathematical investigation two years ago
in vector calculus, orbital mechanics and geometry and considering that the data set is from one of the most credible organizations (NASA and JPL), I had chosen this
dataset.

What we are essentially trying to gauge through this sonification is the velocity and relative 'brightness' of an astronomical object in context. We are mapping velocity
to amplitude and the brightness magnitude to the reverb time. Brightness refers to the Electromagnetic radiation that falls within infrared or even visible
spectra.

We are not mapping the data of H(Brightness) in a traditional method. Most commonly, we associate relatively big numbers to proportionality in other contexts.
i.e. if I increase one number, I increase another quantity representative or related to the previous quantity. In this case, the brightness is actually inversely
proportional to the mapping of reverb time. So if there is a higher H, the reverb time is quick. This is to give an ACCURATE sense of perception of 
electromagentic radiation and frequency even if it does not fall in our range of perception. This psychocognitive leveraging is to prevent dissociation. For example,
People hear higher frequencies in birds and lower frequencies in bigger animals, not vice versa. 

We are first processing the data in excel, scaling the data of the velocity to ratios from 0 to 1 by simply dividing the selected value by the range 
of the minimum to the maximum.

To process the data of H (brightness), we are actually subtracting the selected data from the maximum of the given field and then dividing by the range of the minimum and 
maximum and then multiplying by -1. 

We then process this data in Python to generate a tabular score in the form of an ASCII coded string, this is the DATA FILES processing to score python file.

We then play this score into an instrument that plays a mono wav file with affect reverb, which is the CSOUND interface file.

This sonification was mostly treated as a granular synthesizer, as the source audio is a short-duration event, with each event being different reverberation values and amplitudes.
