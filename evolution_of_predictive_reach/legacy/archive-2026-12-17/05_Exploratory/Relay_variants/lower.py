from original.priced_relay import curve
from scipy.optimize import brentq
import numpy as np
def W(z,f,v):return curve(z*np.array([1-f,f*(1-v),f*v]))
for A in [20,80,320,5000]:
 for z in [.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95]:
  if A*W(z,0,0)[0]<=1:continue
  f1=brentq(lambda f:A*(1-f)*W(z,f,0)[0]-1,0,1)
  g2=A*(1-f1)*W(z,f1,0)[1]/2-1
  if g2<=0:continue
  # In case of displacement must check 1 fails to invade; otherwise compute joint
  f=brentq(lambda f:A*(1-f)*W(z,f,.5)[1]-2,0,1)
  w=W(z,f,.5)
  g1=2*w[0]/w[1]-1
  print(A,z,'g2 %+.3f, g1 %+.4f g3 %+.4f'%(g2,g1, 2*w[2]/(3*w[1])-1))
