import subprocess


def process_res(_res: str) -> None:
    res = _res.lower()

    if res == "yes":
        print("Updating\n")
        command = "sudo apt update && sudo apt upgrade"
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True,
        )

        print(f"{result.stdout.strip()}\n")

    elif res == "no":
        print("not updating")
    else:
        print("Could not understand input so won't update")


def main():
    res = input("Would you like to update?(Yes/No)")

    process_res(res)


if __name__ == "__main__":
    main()
