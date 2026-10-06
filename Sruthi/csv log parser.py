import csv
from collections import Counter


def parse_logs(path):
    a = []

    try:
        f = open(path,"r")
        r = csv.DictReader(f)

        for x in r:

            if "timestamp" not in x:
                print("bad row")
                continue

            if "level" not in x:
                print("bad row")
                continue

            if "message" not in x:
                print("bad row")
                continue

            if x["level"] == "":
                print("no level")
                continue

            a.append({
                "timestamp":x["timestamp"],
                "level":x["level"],
                "message":x["message"]
            })

        f.close()

    except FileNotFoundError:
        print("file not found")

    return a


def filter_by_level(logs,level):
    a=[]

    for x in logs:
        if x["level"].lower()==level.lower():
            a.append(x)

    return a


def filter_by_date_range(logs,start_date,end_date):
    a=[]

    for x in logs:
        d=x["timestamp"][:10]

        if d>=start_date and d<=end_date:
            a.append(x)

    return a


def generate_summary(logs):

    a=[]
    b=[]

    for x in logs:
        a.append(x["level"])
        b.append(x["message"])

    c=Counter(a)
    d=Counter(b)

    if len(d)>0:
        e=d.most_common(1)[0][0]
    else:
        e=""

    z={}
    z["total_lines"]=len(logs)
    z["level_counts"]=dict(c)
    z["most_common_message"]=e

    return z


def write_report(summary,path):

    try:
        f=open(path,"w")

        for x in summary:
            f.write(str(x)+": "+str(summary[x])+"\n")

        f.close()

        print("done")

    except OSError:
        print("error")


if __name__=="__main__":

    x=parse_logs("logs.csv")

    print(x)

    y=filter_by_level(x,"ERROR")
    print(y)

    z=filter_by_date_range(x,"2026-08-20","2026-08-20")
    print(z)

    s=generate_summary(x)
    print(s)

    write_report(s,"report.txt")