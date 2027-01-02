set -e
R=/home/claude/phapnv-kpi-thang-09
for V in E HE O; do
 cp /tmp/w/S79_jan_$V.pkl /tmp/w/S79.pkl
 cd $R && git checkout index.html version.json
 YR=2027 YM=2027-01 MM=01 python3 /tmp/w/refresh_l1.py 02/01 0 | tail -1
 python3 /tmp/w/jan_patch.py $V
 case $V in E) D=ct-e;; HE) D=ct-he;; O) D=;; esac
 if [ -n "$D" ]; then mkdir -p $R/$D; cp $R/index.html $R/$D/index.html; cp $R/version.json $R/$D/version.json; git checkout index.html version.json; fi
done
