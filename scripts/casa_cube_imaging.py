import os

vis = [
    'GMC37_M33_X5f5_targets.ms', 'GMC37_M33_X800a_targets.ms',
    'GMC37_M33_X829a_targets.ms', 'GMC37_M33_X8e0e_targets.ms',
    'GMC37_M33_Xb4d_targets.ms', 'GMC37_M33_Xf971_targets.ms'
]

os.system('rm -rf M33_GMC37_CO_Cube.*')

tclean(vis=vis,
       imagename='M33_GMC37_CO_Cube',
       field='M33SNR_35',
       specmode='cube',
       outframe='LSRK',
       deconvolver='multiscale',
       scales=[0, 5, 15],
       imsize=1024,
       cell='0.1arcsec',
       weighting='briggs',
       robust=0.5,
       niter=5000,
       threshold='0.05mJy',
       interactive=False)
