def clean_names(text):
    ben = text.strip().split()
    mers = ", ". join(ben)
    vedro = mers.title()
    return vedro
def main ():
    spisok = ["  аННА    иВАН   МАРИЯ  ", " пЕТР ", "     "]
    for audi in spisok:
        delaet = clean_names(audi)
        print(f"исправленный список: {delaet}")
if __name__ == "__main__":
    main()