cd /home/user/scratch
while ! grep -q TRXUSDT dl5b.log; do sleep 10; done
printf "%s\n" "btc 15,5,1" "eth 15,5,1" "xau 15,5,1" "eurusd 15,5,1" "solusdt 15,5" "bnbusdt 15,5" "xrpusdt 15,5" "dogeusdt 15,5" "adausdt 15,5" "linkusdt 15,5" "avaxusdt 15,5" "ltcusdt 15,5" "bchusdt 15,5" "dotusdt 15,5" "xlmusdt 15,5" "uniusdt 15,5" "trxusdt 15,5" | xargs -P 4 -L 1 sh -c 'python3 s73.py $0 $1 > s73_$0.log 2>&1'
echo XONG > s73_done
