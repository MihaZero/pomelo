def select_orders(codes):
    ben = filter(lambda x: (len(x.strip())==8 and x.strip()[:4].upper()=="ORD-" and x.strip()[4:].isdigit()), codes)
    return [x.strip().upper() for x in ben]
def main():
    audi = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    audi2 = []
    print(f"исправленный список: {select_orders(audi)}")
    print(f"исправленный список: {select_orders(audi2)}")
if __name__ == "__main__":
    main()
