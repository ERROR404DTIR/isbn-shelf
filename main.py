#!/usr/bin/env python3
import argparse,csv,json,re
from pathlib import Path
def valid(s):
 s=re.sub(r"[-\\s]","",s).upper()
 if len(s)==10 and re.fullmatch(r"\\d{9}[\\dX]",s):return sum((10-i)*(10 if c=="X" else int(c)) for i,c in enumerate(s))%11==0
 if len(s)==13 and s.isdigit():return sum(int(c)*(1 if i%2==0 else 3) for i,c in enumerate(s))%10==0
 return False
p=argparse.ArgumentParser(description="ISBN validator and local book catalogue");p.add_argument("isbn",nargs="?");p.add_argument("--add",nargs=2,metavar=("ISBN","TITLE"));p.add_argument("--list",action="store_true");p.add_argument("--catalog",type=Path,default=Path("books.json"));p.add_argument("--csv",type=Path);a=p.parse_args()
data=json.loads(a.catalog.read_text()) if a.catalog.exists() else []
if a.add:
 code,title=a.add
 if not valid(code):p.error("Invalid ISBN checksum")
 if any(x["isbn"]==code for x in data):p.error("ISBN already catalogued")
 data.append({"isbn":code,"title":title});a.catalog.write_text(json.dumps(data,ensure_ascii=False,indent=2));print("Added")
elif a.list:
 for x in data:print(x["isbn"],x["title"])
elif a.csv:
 with a.csv.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=["isbn","title"]);w.writeheader();w.writerows(data)
 print("Exported",len(data),"books")
elif a.isbn:print("VALID" if valid(a.isbn) else "INVALID")
else:p.print_help()
