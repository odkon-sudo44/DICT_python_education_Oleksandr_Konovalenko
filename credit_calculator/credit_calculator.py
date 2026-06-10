import math
import sys


def parse_args():
    args = {}
    for arg in sys.argv[1:]:
        if arg.startswith("--") and "=" in arg:
            key, value = arg[2:].split("=", 1)
            print(key, value)
            args[key] = value
    return args


def get_float(args, key):
    if key not in args:
        return None
    try:
        return float(args[key])
    except ValueError:
        return None


def credit_calculator(type, payment, principal, periods, interest):

    if type == "" or type not in ["annuity", "diff"]:
        print("Incorrect parameters")
        return

    if type == "diff" and payment is not None:
        print("Incorrect parameters")
        return

    if interest is None:
        print("Incorrect parameters")
        return

    values = [payment, principal, periods, interest]
    given = [v for v in values if v is not None]

    if len(given) < 3:
        print("Incorrect parameters")
        return

    for v in given:
        if v < 0:
            print("Incorrect parameters")
            return

    i = interest / 100 / 12

    if type == "diff":
        if principal is None or periods is None:
            print("Incorrect parameters")
            return

        n = int(periods)
        total = 0
        for m in range(1, n + 1):
            d = principal / n + i * (principal - (principal * (m - 1)) / n)
            d = math.ceil(d)
            total += d
            print(f"Month {m}: payment is {d}")
        overpayment = math.ceil(total - principal)
        print(f"\nOverpayment = {overpayment}")
        return

    if type == "annuity":

        if periods is None:
            if principal is None or payment is None:
                print("Incorrect parameters")
                return
            n = math.ceil(math.log(payment / (payment - i * principal), 1 + i))
            years = n // 12
            months = n % 12
            result = "It will take "
            if years > 0:
                result += f"{years} year{'s' if years != 1 else ''}"
            if years > 0 and months > 0:
                result += " and "
            if months > 0:
                result += f"{months} month{'s' if months != 1 else ''}"
            result += " to repay this loan!"
            print(result)
            overpayment = math.ceil(n * payment - principal)
            print(f"Overpayment = {overpayment}")
            return

        if payment is None:
            if principal is None:
                print("Incorrect parameters")
                return
            n = int(periods)
            a = principal * (i * (1 + i) ** n) / ((1 + i) ** n - 1)
            a = math.ceil(a)
            print(f"Your annuity payment = {a}!")
            overpayment = math.ceil(a * n - principal)
            print(f"Overpayment = {overpayment}")
            return

        if principal is None:
            n = int(periods)
            p = payment * (((1 + i) ** n - 1) / (i * (1 + i) ** n))
            p = math.floor(p)
            print(f"Your loan principal = {p}!")
            overpayment = math.ceil(payment * n - p)
            print(f"Overpayment = {overpayment}")
            return

        print("Incorrect parameters")
        return


def main():
    args = parse_args()

    type = args.get("type", "")
    payment = get_float(args, "payment")
    principal = get_float(args, "principal")
    periods = get_float(args, "periods")
    interest = get_float(args, "interest")

    credit_calculator(type, payment, principal, periods, interest)


if __name__ == "__main__":
    main()