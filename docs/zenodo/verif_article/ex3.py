import audit297 as A
perfect,allr=A.audit(11)
B1=perfect[0]; B2=perfect[1]
print('B1 U',len(B1[3]),'B2 U',len(B2[3]))
r=B1[2][0]^B1[2][1]^B2[2][1]
print('sum in R?', r in allr, '| weight',r.bit_count())
# other variants for context
cnt=0;tot=0
for x in B1[2]:
    pass
print('EXAMPLE_DONE')
