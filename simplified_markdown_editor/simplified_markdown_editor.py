class UnknownFormat(Exception):

    def __init__(self, message="Unknown formatting type or command"):
        self.message = message
        super().__init__(self.message)

class UnknownIndexValue(Exception):

    def __init__(self, message="The level should be within the range of 1 to 6."):
        self.message = message
        super().__init__(self.message)

class ZeroIndexList(Exception):

    def __init__(self, message="The number of rows should be greater than zero"):
        self.message = message
        super().__init__(self.message)


print("""
Available formatters: plain bold italic header link inline-code ordered-
list unordered-list new-line

Special commands: !help !done
""")

# File init

def init_file(text):
    with open("output.md", "w") as f:

        final_text = "".join(text)
        f.write(final_text)

# Text handling

def format_bold():
    text = input("Text: > ")
    return f"**{text}**"


def format_header():
    while True:
        try:
            level = int(input("Level: > "))
            if level < 1 or level > 6:
                raise UnknownIndexValue()
            break
        except UnknownIndexValue as error:
            print(error)
        except ValueError:
            print("The level should be a number!")

    text = input("Text: > ")
    return f"{'#' * level} {text}\n"



def format_link():
    label = input("Label: > ")
    url = input("URL: > ")
    return f"[{label}]({url})"

def format_plain():
    text = input("Text: > ")
    return f"{text}"

def format_italic():
    text = input("Text: > ")
    return f"*{text}*"

def format_inline_code():
    text = input("Text: > ")
    return f"`{text}`"


def format_ordered_list():
    while True:
        try:
            amount_of_items = int(input("Number of rows: > "))
            if amount_of_items <= 0:
                raise ZeroIndexList("The number of rows should be greater than zero")
            break
        except ZeroIndexList as err:
            print(err)
        except ValueError:
            print("You have to enter a number!")

    rows = []

    for i in range(1, amount_of_items + 1):
        row_text = input(f"Row #{i}: > ")
        rows.append(f"{i}. {row_text}")

    return "\n".join(rows) + "\n"


def format_unordered_list():
    while True:
        try:
            amount_of_items = int(input("Number of rows: > "))
            if amount_of_items <= 0:
                raise ZeroIndexList("The number of rows should be greater than zero")
            break
        except ZeroIndexList as err:
            print(err)
        except ValueError:
            print("You have to enter a number!")

    rows = []

    for i in range(1, amount_of_items + 1):
        row_text = input(f"Row #{i}: > ")
        rows.append(f"* {row_text}")

    return "\n".join(rows) + "\n"

def format_new_line():
    return "\n"

available_formatters = {
    "plain": format_plain,
    "bold": format_bold,
    "header": format_header,
    "link": format_link,
    "italic": format_italic,
    "inline-code": format_inline_code,
    "ordered-list": format_ordered_list,
    "unordered-list": format_unordered_list,
    "new-line": format_new_line
}

document = []


# main loop

while True:

    formatter = input("Choose a formatter: > ")

    if formatter == "!done":
        init_file(document)
        break
    elif formatter == "!help":
        print("Available formatters: plain bold italic header link inline-code ordered-list unordered-list new-line")
        print("Special commands: !help !done")
        continue

    try:
        if formatter in available_formatters:
            formatted_string = available_formatters[formatter]()
            document.append(formatted_string)
            print("".join(document))
        else:
            raise UnknownFormat()
    except UnknownFormat as error_message:
        print(error_message)