imhead(imagename='M33_GMC37_CO_Cube.image', mode='put', hdkey='restfreq', hdvalue='230.538GHz')

immath(imagename='M33_GMC37_CO_Cube.image', 
       expr='IM0 * 173.0', 
       outfile='M33_GMC37_K.image')

immoments(imagename='M33_GMC37_K.image',
           moments=[0],
           chans='923~924', 
           outfile='GMC37_Final_Mom0_again.image')
