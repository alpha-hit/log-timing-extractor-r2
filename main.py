import glob,re
p=glob.glob('/input/*')[0]
open('/out%sout'%p[3:-2],'w').write('%d'%sum(map(int,re.findall(r'took=(\d{1,30})ms',open(p).read()))))