import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf8')); print(f[-12:],'ok' if d.get('ok') else 'NO OK'); v=set()
    def w(o):
        if isinstance(o,dict):
            if o.get('severity') in('error','warning') and 'nested_structure' not in str(o.get('code')):
                t=(o['severity'],o.get('code'),o.get('selector'),o.get('time'),str(o.get('message'))[:200])
                if t not in v: v.add(t); print('  ',*t)
            for x in o.values(): w(x)
        elif isinstance(o,list):
            for x in o: w(x)
    w(d)
