# usage: one.sh V  (builds root index.html for variant V with zero + patch)
set -e
V=${1:-O}
cp /tmp/w/S79_jan_$V.pkl /tmp/w/S79.pkl
cd /home/claude/phapnv-kpi-thang-09; git show 5476e33:index.html > index.html; git show 5476e33:version.json > version.json
YR=2027 YM=2027-01 MM=01 python3 /tmp/w/refresh_l1.py 02/01 0 | tail -1
python3 /tmp/w/jan_zero.py
python3 /tmp/w/jan_patch.py $V
