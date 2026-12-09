import os

TEXT = "Five stars. The vet sniffed my butt, called me a good boy, and paid me in biscuits. I have already booked my next appointment. I do not know what an appointment is, but I have booked three."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
