#!/usr/bin/env python3
"""ISBN validator and local book catalogue; standard library only."""
import argparse,csv,json,re,sys
from pathlib import Path
def clean(s): return re.sub(r"[-\s]","",s).upper()
def valid_isbn(s):
 s=clean(s)
 if len(s)==10:
  if not re.fullmatch(r"\d{9}[\dX]",s): return False
  return sum((10-i)*(10 if c=="X" else int(c)) for i,c in enumerate(s))%11==0
 if len(s)==13 and s.isdigit():
  return sum(int(c)*(1 if i%2==0 else 3) for i,c in enumerate(s))%10==0
 return False
def main():
 p=argparse.ArgumentParser(description="Check ISBNs or manage a local JSON catalogue")
 p.add_argument("isbn",nargs="?");p.add_argument("--catalog",type=Path,default=Path("books.json"));p.add_argument("--add",nargs=2,metavar=("ISBN","TITLE"));p.add_argument("--list",action="store_true");p.add_argument("--csv",type=Path)
 a=p.parse_args()
 data=json.loads(a.catalog.read_text()) if a.catalog.exists() else []
 if a.add:
  isbn,title=a.add
  if not valid_isbn(isbn): p.error("Invalid ISBN checksum")
  if any(x["isbn"]==clean(isbn) for x in data): p.error("ISBN already exists")
  data.append({"isbn":clean(isbn),"title":title});a.catalog.write_text(json.dumps(data,ensure_ascii=False,indent=2));print("Added.");return
 if a.list:
  for x in data: print(f'{x["isbn"]}  {x["title"]}')
  return
 if a.csv:
  with a.csv.open("w",newline="",encoding="utf-8") as f:
   w=csv.DictWriter(f,fieldnames=["isbn","title"]);w.writeheader();w.writerows(data)
  print(f"Exported {len(data)} books.");return
 if a.isbn: print("VALID" if valid_isbn(a.isbn) else "INVALID");return
 p.print_help()
if __name__=="__main__": main()
