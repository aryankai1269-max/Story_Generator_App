# ============================================================
#   Mad Libs Story Generator
#   A fun command-line word game with dramatic story reveal
# ============================================================

import time
import random


# ------------------------------------------------------------
# SECTION 1: User Input Collection
# ------------------------------------------------------------

def get_user_inputs():
    """
    Collects all word inputs from the user with validation.
    Returns a dictionary of all inputs.
    """
    print("\n" + "=" * 55)
    print("   🎭  MAD LIBS STORY GENERATOR  🎭")
    print("=" * 55)
    print("  Fill in the blanks — don't think too hard!")
    print("  The sillier your words, the better the story.")
    print("=" * 55 + "\n")

    def ask(prompt):
        """Helper: keeps asking until user gives a non-empty answer."""
        while True:
            value = input(f"  {prompt}: ").strip()
            if value:
                return value
            print("  ⚠  Please enter something — don't leave it blank!\n")

    print("  📝  Enter your words below:\n")

    inputs = {
        "name":       ask("👤  A person's name          "),
        "place":      ask("📍  A place                  "),
        "noun1":      ask("🔲  A noun (thing)           "),
        "noun2":      ask("🔲  Another noun             "),
        "verb1":      ask("⚡  A verb (action word)     "),
        "verb2":      ask("⚡  Another verb             "),
        "adjective1": ask("🎨  An adjective (describing)"),
        "adjective2": ask("🎨  Another adjective        "),
        "food":       ask("🍽  A food item              "),
        "animal":     ask("🐾  An animal                "),
        "number":     ask("🔢  A number                 "),
        "body_part":  ask("💪  A body part              "),
        "emotion":    ask("😮  An emotion               "),
        "exclamation":ask("📢  An exclamation (Wow/Yikes)"),
    }

    return inputs


# ------------------------------------------------------------
# SECTION 2: Story Templates
# ------------------------------------------------------------

def generate_story(inputs):
    """
    Picks a random story template and fills it with user inputs.
    Returns the complete story as a string.
    """

    # Unpack inputs for cleaner use inside templates
    name        = inputs["name"]
    place       = inputs["place"]
    noun1       = inputs["noun1"]
    noun2       = inputs["noun2"]
    verb1       = inputs["verb1"]
    verb2       = inputs["verb2"]
    adj1        = inputs["adjective1"]
    adj2        = inputs["adjective2"]
    food        = inputs["food"]
    animal      = inputs["animal"]
    number      = inputs["number"]
    body_part   = inputs["body_part"]
    emotion     = inputs["emotion"]
    exclamation = inputs["exclamation"]

    # --- Three different story templates to pick from randomly ---

    story1 = f"""
THE GREAT ADVENTURE OF {name.upper()}

One {adj1} morning, {name} woke up in {place} and immediately
stepped on a {noun1}. "{exclamation}!" they shouted, grabbing
their {body_part} in {emotion}.

Determined to have a better day, {name} decided to {verb1}
all the way to the market to buy some {food}. But halfway there,
a {adj2} {animal} appeared out of nowhere and started to {verb2}
aggressively toward them.

{name} ran for exactly {number} seconds before tripping over a
{noun2} left in the middle of the road. The {animal} stopped,
sniffed the {food}, and walked away in disappointment.

In the end, {name} returned home with no {food}, a bruised
{body_part}, and a story nobody would ever believe.

Moral of the story: always check for {noun1}s before getting
out of bed in {place}.
"""

    story2 = f"""
THE MYSTERIOUS CASE OF THE {noun1.upper()}

It was a {adj1} night in {place} when {name} first discovered
the {noun1}. It was sitting there, looking suspiciously {adj2},
right next to a half-eaten plate of {food}.

"{exclamation}!" whispered {name}, filled with {emotion}.
They reached out their {body_part} and tried to {verb1} it —
but it moved!

Suddenly, a {adj2} {animal} burst through the window, grabbed
the {noun2}, and began to {verb2} in circles exactly {number}
times. {name} stood frozen, unable to explain what was happening.

The next morning, the {noun1} was gone. The {food} was gone.
The {animal} was gone. Only a note remained, which read:

    "You should have {verb1}ed when you had the chance.
     Signed — The {noun2}."

{name} never spoke of that night again.
"""

    story3 = f"""
{name.upper()}'S GUIDE TO SURVIVING {place.upper()}

Step 1: Never {verb1} near a {adj1} {animal}. Trust me on this.
        I learned this the hard way after losing my {body_part}.

Step 2: Always carry at least {number} units of {food}.
        It is the local currency in {place}, apparently.

Step 3: If you see a {noun1}, do NOT {verb2}. Simply stand still,
        feel {emotion}, and wait for it to {verb1} away on its own.

Step 4: The {adj2} {noun2} you'll find near the market?
        Completely harmless — unless you say "{exclamation}" near it.

Step 5: When all else fails, blame everything on the {animal}.
        Everyone in {place} already does.

"{exclamation}!" — {name}, probably.

This has been your official survival guide. You're on your own now.
"""

    # Pick a random story
    templates = [story1, story2, story3]
    chosen_story = random.choice(templates)

    return chosen_story


# ------------------------------------------------------------
# SECTION 3: Dramatic Word-by-Word Printing
# ------------------------------------------------------------

def print_dramatically(story):
    """
    Prints the story word by word with time delays for dramatic effect.
    Handles punctuation pauses naturally.
    """
    print("\n" + "=" * 55)
    print("  📖  Your story is being revealed...")
    print("=" * 55 + "\n")

    time.sleep(0.8)  # suspenseful pause before story starts

    words = story.split(" ")

    for word in words:
        print(word, end=" ", flush=True)

        # Longer pause after sentence-ending punctuation
        if any(word.endswith(p) for p in [".", "!", "?", "..."]):
            time.sleep(0.45)
        # Medium pause after commas and colons
        elif any(word.endswith(p) for p in [",", ":", ";"]):
            time.sleep(0.2)
        # Short pause after every other word
        else:
            time.sleep(0.12)

    print("\n\n" + "=" * 55)
    print("  ✅  The End!")
    print("=" * 55 + "\n")


# ------------------------------------------------------------
# SECTION 4: Replay Option
# ------------------------------------------------------------

def ask_replay():
    """Asks the user if they want to play again. Returns True/False."""
    while True:
        choice = input("  🔄  Play again with new words? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        elif choice in ("n", "no"):
            return False
        else:
            print("  ⚠  Please type 'y' for yes or 'n' for no.\n")


# ------------------------------------------------------------
# SECTION 5: Main Program
# ------------------------------------------------------------

def main():
    """Main function — runs the full game loop."""

    while True:
        # Step 1: Collect words from the user
        inputs = get_user_inputs()

        # Step 2: Build the story using those words
        story = generate_story(inputs)

        # Step 3: Reveal the story dramatically
        print_dramatically(story)

        # Step 4: Ask to play again
        if not ask_replay():
            print("\n  Thanks for playing Mad Libs!")
            print("  May your stories always be {adj1} and your {noun1}s plentiful.\n")
            break


# Entry point
if __name__ == "__main__":
    main()