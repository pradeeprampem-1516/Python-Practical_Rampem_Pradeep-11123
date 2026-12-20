# Name: Rampem Pradeep
# Roll Number: RU-25-11123

from collections import Counter
from datetime import datetime
logs=[
"2026-12-01 09:00:00 INFO Server started","2026-12-01 09:05:00 INFO User login",
"2026-12-01 09:10:00 WARNING Memory usage high","2026-12-01 09:15:00 ERROR Database failed",
"2026-12-01 09:20:00 INFO Request processed","2026-12-01 09:25:00 INFO User logout",
"2026-12-01 09:30:00 WARNING Disk space low","2026-12-01 09:35:00 ERROR File not found",
"2026-12-01 09:40:00 INFO Backup started","2026-12-01 09:45:00 INFO Backup completed",
"2026-12-01 09:50:00 WARNING Slow response","2026-12-01 09:55:00 ERROR Service unavailable",
"2026-12-01 10:00:00 INFO Health check passed","2026-12-01 10:05:00 INFO Session created",
"2026-12-01 10:10:00 WARNING CPU usage high","2026-12-01 10:15:00 ERROR Authentication failed",
"2026-12-01 10:20:00 INFO Report generated","2026-12-01 10:25:00 INFO Request processed",
"2026-12-01 10:30:00 WARNING Network delay","2026-12-01 10:35:00 ERROR Application error"]
with open("server.log","w") as f: f.write("\\n".join(logs)+"\\n")
with open("server.log","r") as f: lines=f.readlines()
levels={"INFO":0,"WARNING":0,"ERROR":0}; words=[]
for line in lines:
    for level in levels:
        if level in line: levels[level]+=1
    words.extend(w.strip(".,:;!?").lower() for w in line.split())
report=["SERVER LOG REPORT",f"Total lines: {len(lines)}",f"Total words: {len(words)}",
        f"Total characters: {sum(map(len,lines))}",f"Severity counts: {levels}",
        f"Top 5 words: {Counter(words).most_common(5)}"]
with open("report.txt","w") as f: f.write("\\n".join(report))
with open("audit.txt","a") as f: f.write("Executed: "+datetime.now().isoformat(timespec="seconds")+"\\n")
print("\\n".join(report)); print("Created server.log, report.txt and audit.txt")
