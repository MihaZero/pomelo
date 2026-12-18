def parse_item(line):
   mer1,palka1,mer2= line.partition("|")
   mer3,palka2,mer4 = mer2.partition("|")
   a = mer1.strip()
   b = mer3.strip()
   c =mer4.strip()
   if palka1 == "|" and palka2 == "|" and a!="" and b != "" and c.isdigit() and int(c)>0:
      return a.upper(),b,int(c)
   else:
      return None
def main ():
   bent = [" bk-12 | Тетрадь | 4 "," pen-1|Ручка|0","a-3|Ластик|два","x-2|Папка"]
   for audi in bent:
    delaet = parse_item(audi)
    print(f"исправленный список: {delaet}")
if __name__ == "__main__":
    main()