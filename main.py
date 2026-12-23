import glob
import re

source = glob.glob('/input/*.in')[0]
text = open(source).read()
timings = re.findall(r'took=(\d{1,30})ms', text)
total = sum(map(int, timings))
open('/output/' + source[7:-3] + '.out', 'w').write(str(total))
