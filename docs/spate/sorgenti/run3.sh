for a in cov-pump asta st-pump formati cov-forza st-forza cov-sali st-sali cov-sonno st-sonno;do ../bv/bin/python jar.py $a R-$a.png 1500 1500 20 >l-$a.txt 2>&1;echo $a;done
for a in forza-f sali-f sonno-f pump-s;do ../bv/bin/python jar.py $a R-$a.png 1080 1350 20 >l-$a.txt 2>&1;echo $a;done
python3 ritocco.py
