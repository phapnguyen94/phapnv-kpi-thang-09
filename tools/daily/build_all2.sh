set -e
R=/home/claude/phapnv-kpi-thang-09
export DONE=fx,mtn,rv,tgt,ton,vt,lt,game
for V in E HE O; do
 bash /tmp/w/one2.sh $V
 case $V in E) D=ct-e;; HE) D=ct-he;; O) D=;; esac
 if [ -n "$D" ]; then mkdir -p $R/$D; cp $R/index.html $R/$D/index.html; cp $R/version.json $R/$D/version.json; fi
done
