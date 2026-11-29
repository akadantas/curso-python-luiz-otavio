#uso do format

a = 'b'
b = 'c'
c = 'aaa'
d = 1.2333
e = 1.4332

string='a= {n1} b= {n2} c= {n3} d= {n4} e= {n5:.2f}'
formato=string.format(n1=a, n2=b, n3=c, n4=d, n5=e)

print(formato)