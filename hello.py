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
    ],
    "checks": ["== -1", "< 0", "!= -1"],
}


CHALLENGE_2 = {
    "name": "forgotten_cleanup",
    "lesson": "This program creates many channels in a loop. Channels use up system resources.",
    "code": r"""#include <stdio.h>
#include <sys/neutrino.h>

int main(void) {
    for (int i = 0; i < 1000; i++) {
        int chid = ChannelCreate(0);
        if (chid == -1) {
            printf("Failed at %d\n", i);
            return 1;
        }
    }
    printf("Done\n");
    return 0;
}
""",
    "hints": [
        "Hint 1: The program creates things but never gives them back.",
        "Hint 2: Look for a function that is the opposite of ChannelCreate.",
        "Answer: Call ChannelDestroy(chid) when you are finished with each channel.",
    ],
    "checks": ["ChannelDestroy"],
}

CHALLENGES = [CHALLENGE, CHALLENGE_2]

def generate(challenge):
    folder = Path(challenge["name"])
    if (folder / "main.c").exists():
        answer = input("This project already exists. Overwrite it and lose your changes? (y/n): ")
        if answer.strip().lower() != "y":
            print("Keeping your existing files.")
            return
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


def choose_challenge():
    print("Pick a challenge:")
    for number, challenge in enumerate(CHALLENGES, start=1):
        print(f"  {number}. {challenge['name']}")
    pick = int(input("Number: "))
    return CHALLENGES[pick - 1]


challenge = choose_challenge()
generate(challenge)
print()
print("LESSON:", challenge["lesson"])
print(f"Open {challenge['name']}/main.c, find the mistake, fix it, save, then type 'check'.")


level = 0
print("Type 'hint', 'check', or 'quit'.")
while True:
    choice = input("> ").strip()
    if choice == "hint":
        if level < len(challenge["hints"]):
            give_hint(challenge, level)
            level += 1
        else:
            print("No more hints!")
    elif choice == "check":
        check_fix(challenge)
    elif choice == "quit":
        break