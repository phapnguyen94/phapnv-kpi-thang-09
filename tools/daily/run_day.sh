set -e
cd /tmp/w
D=$1;EL=$2
python3 refresh_l1.py $D/12 $EL 2>&1 | tail -1
python3 inj2.py 2>&1 | tail -1
python3 cev_apply.py 2>&1 | tail -1
python3 cmbf_apply.py 2>&1 | tail -1
python3 lt_write.py 2>&1 | tail -1
python3 aso_apply.py 2>&1 | tail -2
python3 ov_apply.py go 2>&1 | tail -2
python3 chn_apply.py $D 2>&1 | tail -1
python3 ovw2_apply.py $D 2>&1 | tail -1
python3 ovtot_apply.py $D 2>&1 | tail -1
python3 mtn_write.py 2>&1 | tail -1
python3 mtn_apply.py 2>&1 | tail -1
python3 rv_build.py 2>&1 | tail -1
python3 rv_write.py 2>&1 | tail -2
python3 dp_apply.py 2>&1 | tail -2
