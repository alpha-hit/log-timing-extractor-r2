import re,glob
[p]=glob.glob('/input/*')
open('/out%sout'%p[3:~1],'w').write('%d'%sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read()))))