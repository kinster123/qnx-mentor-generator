from pathlib import Path

CHALLENGE = {
    "name": "silent_failure",
    "lesson": "This program creates a channel, which is how QNX processes receive messages.",
    "code": (
        '#include <stdio.h>\n'
        '#include <sys/neutrino.h>\n\n'
        'int main(void) {\n'
        '    int chid = ChannelCreate(0);\n'
        '    printf("Channel created: %d\\n", chid);\n'
        '    return 0;\n'
        '}\n'
    ),
    "hints": [
        "Hint 1: Something can go wrong on the ChannelCreate line.",
        "Hint 2: What does ChannelCreate return when it fails?",
        "Answer: It returns -1. The code should check for that before using chid.",
    ],        "checks": ["== -1", "< 0", "!= -1"],
}

def generate(challenge):
    folder = Path(challenge["name"])
    folder.mkdir(exist_ok=True)
    (folder / "main.c").write_text(challenge["code"])
    (folder / "LESSON.md").write_text("# Lesson\n\n" + challenge["lesson"] + "\n")
    print(f"Created project in ./{challenge['name']}")

def give_hint(challenge, level):
    print(challenge["hints"][level])
def check_fix(challenge):
    path = Path(challenge["name"]) / "main.c"
    code = path.read_text()
    for text in challenge["checks"]:
        if text in code:
            print("Nice! Your fix looks right.")
            return
    print("Not yet. Try again, or type 'hint'.")
generate(CHALLENGE)

level = 0
print("Type 'hint' for a hint, or 'quit' to stop.")
while True:
    choice = input("> ")
    if choice == "hint":
        if level < len(CHALLENGE["hints"]):
            give_hint(CHALLENGE, level)
            level += 1
        else:
            print("No more hints!")
    elif choice == "check":
        check_fix(CHALLENGE)
    elif choice == "quit":
        break
