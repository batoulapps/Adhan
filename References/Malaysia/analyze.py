import csv, datetime, statistics, collections
from pathlib import Path

keys = 'fajr syuruk dhuhr asr maghrib isha'.split()
times = {}
for line in Path('times.txt').read_text().splitlines():
    z, idx, n, *v = line.split()
    times[z,int(idx),int(n)] = list(map(int,v))
def clock(t):
    return '%02d:%02d'%divmod(t,60)
def minute(s):
    h,m = map(int,s.split(':'))
    assert 0<=h<24 and 0<=m<60
    return h*60+m
def stats(v):
    return [len(v),sum(x<0 for x in v),v.count(0),sum(x>0 for x in v),min(v),max(v),round(statistics.mean(v),3),round(statistics.mean(map(abs,v)),3),sum(abs(x)>1 for x in v)]
fields='days early exact late min max mean mean_absolute outside_1min'.split()
published = collections.defaultdict(dict)
with open('published.csv') as f:
    for row in csv.DictReader(f):
        published[row['zone']][row['date']] = row
records=[]
daily=[]
for loc in csv.DictReader(open('locations.csv')):
    z=loc['zone']
    data = published[z]
    assert len(data) == 365
    deltas=collections.defaultdict(list)
    for n in range(365):
        day=datetime.date(2026,1,1)+datetime.timedelta(days=n)
        row=data[day.isoformat()]
        official=[minute(row[k]) for k in keys]
        city=times[z,0,n]
        refs=[times[z,i+1,n] for i in range(len(loc['refs'].split('|')))]
        # Candidate use of multiple points, checked separately against point 1.
        ref=refs[0].copy()
        if z=='PNG01':
            ref=[(min if i in (1,8) else max)(vals) for i,vals in enumerate(zip(*refs))]
        elif len(refs)>1:
            ref[1]=refs[1][1]
            ref[8]=refs[1][8]
        for i,k in enumerate(keys):
            for name,t in [('city',city),('point1',refs[0]),('zone',ref)]:
                deltas[name,k].append(t[i]-official[i])
                if i==1: deltas[name,'sunrise_down'].append(t[8]-official[1])
                if i==5: deltas[name,'isha17'].append(t[6]-official[5])
                if i==0: deltas[name,'fajr20'].append(t[7]-official[0])
            daily.append([z,day,row['hijri'],k,clock(official[i]),clock(city[i]),clock(ref[i]),city[i]-official[i],ref[i]-official[i],clock(ref[6]) if i==5 else ''])
    for (name,k),v in deltas.items():
        records.append([z,name,k]+stats(v))
    for name in ['city','zone']:
        print(z,name,' '.join('%s:%+.2f[%d,%d]'%(k,statistics.mean(v),min(v),max(v)) for (a,k),v in deltas.items() if a==name and k!='fajr20'))
with open('summary.csv','w') as f:
    w=csv.writer(f);w.writerow(['zone','scenario','event']+fields);w.writerows(records)
with open('daily.csv','w') as f:
    w=csv.writer(f);w.writerow('zone date hijri event published city reference city_minus_published reference_minus_published reference_isha17'.split());w.writerows(daily)
