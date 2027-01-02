set -e
V=${1:-O}
cp /tmp/w/S79_jan0_$V.pkl /tmp/w/S79.pkl
cd /home/claude/phapnv-kpi-thang-09; git show 5476e33:index.html > index.html; git show 5476e33:version.json > version.json
export YR=2027 YM=2027-01 MM=01
cd /tmp/w
for c in "refresh_l1.py 02/01 0" "inj2.py" "cev_apply.py" "cmbf_apply.py" "lt_write.py" "aso_apply.py" "ov_apply.py go" "chn_apply.py 02" "ovw2_apply.py 02" "ovtot_apply.py 02" "dp_apply.py" "jan_zero.py"; do python3 $c >/tmp/w/log_$V.txt 2>&1 || { echo FAIL $c; tail -3 /tmp/w/log_$V.txt; exit 1; }; done
CTV=$V python3 jan_bn.py >/dev/null
python3 jan_du.py
export TEAMDU=1
python3 jan_patch.py $V
