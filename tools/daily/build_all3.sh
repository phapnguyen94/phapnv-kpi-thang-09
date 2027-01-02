set -e
R=/home/claude/phapnv-kpi-thang-09
export DONE=fx,mtn,rv,tgt,ton,vt,lt,game
unset TEAMDU
for V in E HE O; do
 bash /tmp/w/one2.sh $V
 case $V in E) D=ct-e;; HE) D=ct-he;; O) D=;; esac
 if [ -n "$D" ]; then mkdir -p $R/$D; cp $R/index.html $R/$D/index.html; cp $R/version.json $R/$D/version.json; fi
done
for V in E HE O; do
 bash /tmp/w/one_du.sh $V
 case $V in E) D=du/ct-e;; HE) D=du/ct-he;; O) D=du;; esac
 mkdir -p $R/$D; cp $R/index.html $R/$D/index.html; cp $R/version.json $R/$D/version.json
done
# root đã bị ghi đè bởi bản Dự -> dựng lại root O
bash /tmp/w/one2.sh O
