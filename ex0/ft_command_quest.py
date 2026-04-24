import sys

if __name__ == "__main__":
    args = sys.argv
    count = len(args)

    print("=== Command Quest ===")
    print(f"Program name: {args[0]}")

    if count == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {count - 1}")
        i = 1
        for arg in args[1:]:
            print(f"Argument {i}: {arg}")
            i += 1

    print(f"Total arguments: {count}\n")
