import os
x,=os.listdir('/input')
open('/output/'+x[:-2]+'out','w').write(('\n'.join(sorted(open('/input/'+x,newline='').read().split('\n')))+'\n')[1:])