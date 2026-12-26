# STIME: prezzi materie B2B in EUR/kg e costi fissi (barattolo+sleeve+misurino+produzione) da confermare con preventivi
B={'pump':(1.158,20,5.5),'pump10':(1.158,10,4.3),'pump senza citicolina,tirosina,barbabietola':(.658,20,5.5),'pump10 idem':(.658,10,4.3),
'forza':(3.4*20/1000,90,4.3),'sali':((30*2.5+3*8)/1000,20,5.5),'sonno':(3*12/1000+1.4*25/1000+.02+.6*20/1000,60,4.3)}
PR={'pump':[49.9,54.9],'pump10':[29.9],'pump senza citicolina,tirosina,barbabietola':[44.9,49.9],'pump10 idem':[24.9,27.9],'forza':[29.9],'sali':[19.9],'sonno':[24.9]}
for k,(d,n,f) in B.items():
  c=d*n+f
  for p in PR[k]:
    r=[]
    for iva in(1.1,1.22):net=p/iva;m=net-p*.015-.25-c;r.append(f'{m:.1f} ({m/net:.0%})')
    print(f'{k:46}{p:6} costo {c:5.2f} a dose {p/n:.2f} margine iva10/22:',*r)
