def make_rating(students):
    mers = sorted(students, key=lambda x: (-x[1], x[0].lower()))
    return mers
def main():
    audi = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    audi2 = []
    print(f"исправленный список:{make_rating(audi)}")
    print(f"исходный список:{audi}")
    print(f"исправленный список:{make_rating(audi2)}")
if __name__ == "__main__":
    main()