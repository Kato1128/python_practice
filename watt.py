MAX_SECONDS = 1200

def main():
    seconds = get_seconds()
    minutes, rest = divmod(convert(seconds), 60)
    print(f"500W: {seconds} seconds ({minutes} min {rest} sec)")

def get_seconds():
    while True:
        try:
            seconds = int(input("Seconds at 600W: "))
        except ValueError:
            print("Time has to be an integer. ")
            continue

        if 0 < seconds <= MAX_SECONDS:
            return seconds

        print(f"Time has to be between 1 and {MAX_SECONDS}")


def convert(seconds, from_watt=600, to_watt=500):
    return round(seconds * (from_watt/to_watt))


if __name__ == "__main__":
    main()