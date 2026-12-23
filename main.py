import re,glob
p=glob.glob('/input/*.in')[0]
open('/output/'+p[7:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read())))))
