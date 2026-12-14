import os
n,=os.listdir('/input')
open('/output/'+n[:-2]+'out','w').write(('\n'.join(sorted(open('/input/'+n,newline='').read().split('\n')))+'\n')[1:])