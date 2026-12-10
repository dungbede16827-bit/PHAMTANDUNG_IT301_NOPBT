from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """In menu chinh."""
    print()
    print("===== VIETTEL POST - H\u00c0NG CH\u1edc NH\u1eacN H\u00c0NG =====")
    print("1. Xem h\u00e0ng ch\u1edd")
    print("2. L\u1ea5y s\u1ed1")
    print("3. G\u1ecdi kh\u00e1ch ti\u1ebfp theo")
    print("4. Tra v\u1ecb tr\u00ed")
    print("5. Kh\u00e1ch b\u1ecf v\u1ec1")
    print("6. Tho\u00e1t")


def main():
    """Chay menu den khi nguoi dung chon thoat."""
    line = make_line()
    while True:
        show_menu()
        choice = input("Ch\u1ecdn ch\u1ee9c n\u0103ng (1-6): ").strip()
        try:
            if choice == "1":
                print(line.to_text())
                print(f"\u0110ang ch\u1edd: {line.count()} kh\u00e1ch")
            elif choice == "2":
                ticket = take_ticket(line)
                print(f"\u0110\u00e3 c\u1ea5p s\u1ed1 {ticket}. Ph\u00eda tr\u01b0\u1edbc c\u00f3 {line.count() - 1} kh\u00e1ch.")
            elif choice == "3":
                try:
                    ticket = call_next(line)
                except IndexError:
                    print("Kh\u00f4ng c\u00f2n kh\u00e1ch trong h\u00e0ng ch\u1edd.")
                else:
                    print(f"M\u1eddi kh\u00e1ch s\u1ed1 {ticket} \u0111\u1ebfn qu\u1ea7y.")
            elif choice == "4":
                ticket = input("Nh\u1eadp s\u1ed1 th\u1ee9 t\u1ef1 c\u1ea7n tra: ")
                index = position(line, ticket)
                normalized = ticket.strip().upper()
                print(f"{normalized} \u0111ang \u1edf v\u1ecb tr\u00ed {index}, c\u00f2n {index - 1} kh\u00e1ch ph\u00eda tr\u01b0\u1edbc.")
            elif choice == "5":
                ticket = input("Nh\u1eadp s\u1ed1 th\u1ee9 t\u1ef1 kh\u00e1ch b\u1ecf v\u1ec1: ")
                normalized = leave(line, ticket)
                print(f"Kh\u00e1ch s\u1ed1 {normalized} \u0111\u00e3 r\u1eddi h\u00e0ng ch\u1edd.")
            elif choice == "6":
                print("B\u01b0u c\u1ee5c \u0111\u00f3ng c\u1eeda. H\u1eb9n g\u1eb7p l\u1ea1i!")
                break
            else:
                print("L\u1ef1a ch\u1ecdn kh\u00f4ng h\u1ee3p l\u1ec7, vui l\u00f2ng nh\u1eadp s\u1ed1 t\u1eeb 1 \u0111\u1ebfn 6.")
        except ValueError as error:
            print(f"L\u1ed7i: {error}")


if __name__ == "__main__":
    main()
