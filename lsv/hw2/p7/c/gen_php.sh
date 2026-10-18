for m in 4 5 6; do
    n=$((m-1))
    python3 gen_php.py $m $n > php_${m}_${n}.cnf
    ~/Downloads/kissat-4.0.4-apple-arm64 php_${m}_${n}.cnf > out_${m}_${n}.txt
done