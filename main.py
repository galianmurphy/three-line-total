import glob, re
source = glob.glob('/input/*.in')[0]
total = sum(map(int, re.findall(r'took=(\d{1,30})ms', open(source).read())))
open(f'/output/{source[7:-3]}.out', 'w').write(str(total))
