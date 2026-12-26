# asta: scurisce la superficie della polvere vista dall'alto, cosi' il livello si legge netto sulla tacca 10
from PIL import Image,ImageFilter;import numpy as np
im=Image.open('R-asta.png').convert('RGB');a=np.asarray(im).astype(float);m=np.zeros(a.shape[:2])
s=a[795:908,1190:1245];m[795:908,1190:1245]=(s[...,2]>50)&(s[...,2]>s[...,1]*1.05)
m=np.asarray(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.8)))[...,None]/255
Image.fromarray((a*(1-m)+np.array([84,12,13.])*m).astype('u1')).save('R-asta.png')
