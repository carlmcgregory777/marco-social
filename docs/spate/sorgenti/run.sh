P=../bv/bin/python
for a in "linea 2000 1340 24" "scaffale 2000 1300 24" "pump-f 1080 1350 24" "pump-s 1080 1350 24" "forza-f 1080 1350 20" "sali-f 1080 1350 20" "sonno-f 1080 1350 20";do set -- $a;$P jar.py $1 R-$1.png $2 $3 $4 >l-$1.txt 2>&1;echo $1;done
