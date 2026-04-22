# ================================================================
#   TaleWeaver — Mad Libs Story Generator
#   Features: 6 genres, dashboard, story history, save/unsave
#   Built with: Python standard library only (no pip needed)
# ================================================================

import random
import time
import json
import os
import datetime

# ----------------------------------------------------------------
# FILE PATHS
# ----------------------------------------------------------------

HISTORY_FILE = "taleweaver_history.json"

# ----------------------------------------------------------------
# UTILITY HELPERS
# ----------------------------------------------------------------

def clear():
    """Clear the terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def slow_print(text, delay=0.03):
    """Print text character by character for effect."""
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()


def print_dramatic(story):
    """Print story word by word with smart punctuation pauses."""
    print()
    for word in story.split(" "):
        print(word, end=" ", flush=True)
        if any(word.endswith(p) for p in [".", "!", "?", "..."]):
            time.sleep(0.4)
        elif any(word.endswith(p) for p in [",", ";", ":"]):
            time.sleep(0.18)
        else:
            time.sleep(0.10)
    print("\n")


def divider(char="─", width=56):
    print(char * width)


def header(title):
    """Print a clean section header."""
    clear()
    divider("═")
    print(f"  TaleWeaver  ·  {title}")
    divider("═")
    print()


def ask(prompt, allow_empty=False):
    """Ask for input, reject blank unless allowed."""
    while True:
        val = input(f"  {prompt}: ").strip()
        if val or allow_empty:
            return val
        print("  ⚠  Please type something — don't leave it blank!\n")


def ask_choice(prompt, valid_options):
    """Keep asking until user picks a valid option."""
    while True:
        val = input(f"  {prompt}: ").strip().lower()
        if val in valid_options:
            return val
        print(f"  ⚠  Please enter one of: {', '.join(valid_options)}\n")


# ----------------------------------------------------------------
# HISTORY MANAGEMENT (JSON file)
# ----------------------------------------------------------------

def load_history():
    """Load story history from JSON file."""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_history(history):
    """Save story history to JSON file."""
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def add_to_history(history, title, genre, story, saved=False):
    """Add a new story entry to history."""
    entry = {
        "id": len(history) + 1,
        "title": title,
        "genre": genre,
        "story": story,
        "saved": saved,
        "date": datetime.datetime.now().strftime("%d %b %Y, %I:%M %p")
    }
    history.insert(0, entry)  # newest first
    save_history(history)
    return entry


# ----------------------------------------------------------------
# GENRE DEFINITIONS
# ----------------------------------------------------------------

GENRES = {
    "1": {
        "name": "Comedy",
        "emoji": "[C]",
        "desc": "Funny, silly, chaotic",
        "color": "amber"
    },
    "2": {
        "name": "Horror",
        "emoji": "[H]",
        "desc": "Dark, spooky, terrifying",
        "color": "red"
    },
    "3": {
        "name": "Romance",
        "emoji": "[R]",
        "desc": "Sweet, dramatic, emotional",
        "color": "pink"
    },
    "4": {
        "name": "Adventure",
        "emoji": "[A]",
        "desc": "Action, daring, epic",
        "color": "teal"
    },
    "5": {
        "name": "Mystery",
        "emoji": "[M]",
        "desc": "Suspense, twists, clues",
        "color": "purple"
    },
    "6": {
        "name": "Sci-Fi",
        "emoji": "[S]",
        "desc": "Futuristic, weird, space",
        "color": "blue"
    },
}


# ----------------------------------------------------------------
# INPUT COLLECTION — per genre
# ----------------------------------------------------------------

def get_inputs_for_genre(genre_name):
    """
    Collect words from the user.
    Each genre asks for slightly different words for better stories.
    """
    print(f"  Fill in the blanks for your {genre_name} story!\n")
    print("  (Press Enter after each word — don't overthink it!)\n")
    divider()
    print()

    # Common inputs for all genres
    inputs = {
        "name":       ask("A person's name          "),
        "place":      ask("A place                  "),
        "noun1":      ask("A noun (any object)       "),
        "noun2":      ask("Another noun              "),
        "verb1":      ask("A verb (action word)      "),
        "verb2":      ask("Another verb              "),
        "adjective1": ask("An adjective              "),
        "adjective2": ask("Another adjective         "),
        "number":     ask("A number                  "),
        "exclamation":ask("An exclamation (Wow/Yikes)"),
    }

    # Genre-specific extra inputs
    if genre_name == "Comedy":
        inputs["food"]      = ask("A food item               ")
        inputs["animal"]    = ask("An animal                 ")
        inputs["body_part"] = ask("A body part               ")

    elif genre_name == "Horror":
        inputs["creature"]  = ask("A scary creature          ")
        inputs["body_part"] = ask("A body part               ")
        inputs["sound"]     = ask("A scary sound             ")

    elif genre_name == "Romance":
        inputs["emotion"]   = ask("An emotion                ")
        inputs["flower"]    = ask("A flower or gift          ")
        inputs["song"]      = ask("A song or music style     ")

    elif genre_name == "Adventure":
        inputs["weapon"]    = ask("A weapon or tool          ")
        inputs["animal"]    = ask("A wild animal             ")
        inputs["treasure"]  = ask("A treasure or reward      ")

    elif genre_name == "Mystery":
        inputs["clue"]      = ask("A clue or object          ")
        inputs["suspect"]   = ask("A suspect's name          ")
        inputs["location"]  = ask("A suspicious location     ")

    elif genre_name == "Sci-Fi":
        inputs["planet"]    = ask("A planet or galaxy        ")
        inputs["gadget"]    = ask("A futuristic gadget       ")
        inputs["alien"]     = ask("An alien species name     ")

    return inputs


# ----------------------------------------------------------------
# STORY TEMPLATES — 2 per genre (picked randomly)
# ----------------------------------------------------------------

def build_comedy_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    food = w["food"]; animal = w["animal"]
    body = w["body_part"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
THE GREAT {adj1.upper()} ADVENTURE OF {name.upper()}

One {adj1} morning, {name} woke up in {place} and immediately
stepped on a {noun1}. "{excl}!" they shouted, clutching their
{body} in shock.

Determined not to let this ruin their day, {name} decided to
{verb1} all the way to the market to buy some {food}. But halfway
there, a {adj2} {animal} appeared and started {verb2}ing
aggressively in their direction.

{name} ran for exactly {number} seconds before tripping over a
{noun2} left in the middle of the road. The {animal} stopped,
sniffed the {food}, and walked away in disappointment.

In the end, {name} went home hungry, bruised, and deeply confused.
Moral: never {verb1} to the market in {place} on a {adj1} morning.
"""

    t2 = f"""
{name.upper()}'S GUIDE TO SURVIVING {place.upper()}

Rule 1: Never {verb1} near a {adj1} {animal}. I lost my {body}
        doing this. Learn from my mistakes.

Rule 2: Always carry {number} extra {noun1}s. They are the local
        currency of {place}. Nobody told me this. I found out
        the hard way involving a {food} and a very angry shopkeeper.

Rule 3: If a {adj2} stranger offers you a {noun2}, say "{excl}!"
        and {verb2} away immediately. Do not ask questions.

Rule 4: The {food} in {place} is wonderful. But if it smells like
        a {animal}, it is a {animal}. Do not eat the {animal}.

This has been your official survival guide. You're on your own.
Signed, {name}. (Now retired to a quieter {noun1}.)
"""
    return random.choice([t1, t2])


def build_horror_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    creature = w["creature"]; body = w["body_part"]
    sound = w["sound"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
THE {adj1.upper()} THING IN {place.upper()}

It started on a {adj1} night. {name} had just arrived in {place}
when they heard it — a sound like {sound}, coming from behind
the {noun1}.

"{excl}..." {name} whispered, backing away slowly.

The {adj2} {creature} emerged from the shadows, dragging a
{noun2} behind it. {name} tried to {verb1} but their {body}
refused to move. There were {number} of them. There were always
{number} of them.

The last entry in {name}'s journal read:
"Do not {verb2} in {place}. Do not go near the {noun1}.
 Whatever you do — do not make the sound of {sound}."

The journal was found. {name} was not.
"""

    t2 = f"""
{number} REASONS TO NEVER VISIT {place.upper()}

Reason 1: The {noun1}s move at night.
          {name} saw one {verb1} on its own. We don't talk
          about {name} anymore.

Reason 2: The {adj1} {creature} lives under the {noun2}.
          It only comes out when it hears {sound}.
          So stop making that {sound}.

Reason 3: Your {body} will feel wrong after 3 days.
          Not painful. Just... wrong.

Reason 4: There is something {adj2} in the water.
          {name} tried to {verb2} it away.
          "{excl}!" were their last known words.

Reason 5: We don't know what it is. It knows what you are.

Do not visit {place}. This is not a warning. It is a plea.
"""
    return random.choice([t1, t2])


def build_romance_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    emotion = w["emotion"]; flower = w["flower"]
    song = w["song"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
A {adj1.upper()} LOVE STORY IN {place.upper()}

{name} had never felt {emotion} before. Not like this.

It happened on a {adj1} evening in {place}. A stranger
handed them a {flower} and said, "I've been trying to
{verb1} my way to you for {number} years."

"{excl}," whispered {name}, clutching the {noun1}.

They danced to {song} near the old {noun2}. The stranger
was {adj2}, warm, and smelled faintly of {flower}. {name}
tried to {verb2} their feelings but it was no use.

"Stay," said {name}. "Just... stay."

The stranger smiled. In {place}, on that {adj1} night,
{name} finally understood what {emotion} truly meant.

Some stories don't need an ending. This is one of them.
"""

    t2 = f"""
THE {number} THINGS {name.upper()} NEVER SAID

Thing 1: "You make me feel {emotion} every time
          you {verb1} near that {noun1}."

Thing 2: "I bought you a {flower}. Then I ate it.
          I was nervous. I'm sorry."

Thing 3: "In {place}, they say if two people {verb2}
          under the {noun2} at midnight, they'll be
          together for {number} years. Want to try?"

Thing 4: "You are the most {adj1}, {adj2} person
          I have ever seen hold a {noun2} like that."

Thing 5: "{excl}. I think I love you."

In the end, {name} said none of these things.
They hummed {song} softly instead.
Sometimes that's enough.
"""
    return random.choice([t1, t2])


def build_adventure_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    weapon = w["weapon"]; animal = w["animal"]
    treasure = w["treasure"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
{name.upper()} AND THE QUEST FOR THE {treasure.upper()}

The map was clear: travel {number} days through the {adj1}
lands of {place}, defeat the {adj2} {animal}, and claim the
{treasure} from the cave behind the great {noun1}.

{name} had trained for this. They picked up their {weapon},
adjusted their {noun2}, and set off.

Day 1: Learned that the {adj1} lands of {place} are indeed
       very {adj1}. "{excl}!" {name} said, upon discovering
       just how {adj1} things could get.

Day 3: Encountered the {adj2} {animal}. Tried to {verb1} past
       it. The {animal} was unimpressed. {name} had to {verb2}
       for two hours before it lost interest.

Day {number}: Found the {treasure}. It was smaller than expected.
              It was perfect.

"{excl}!" {name} shouted, holding it to the sky.
Worth every {noun1} of the journey.
"""

    t2 = f"""
THE BALLAD OF {name.upper()} OF {place.upper()}

They said it couldn't be done.
They said the {adj1} {animal} guarded the {treasure}.
They said anyone who tried to {verb1} past the {noun1}
never returned.

{name} said: "{excl}."

Armed with a {weapon} and a {adj2} attitude, {name}
crossed {number} mountains, {verb2}ed through the
Valley of {noun2}, and stared the {animal} right in its
{adj1} face.

"Move," said {name}.

The {animal} moved.

They don't tell that part of the story in {place}.
They tell the part where {name} returned with the {treasure}
and simply said: "Told you."

History does not record whether anyone apologised.
"""
    return random.choice([t1, t2])


def build_mystery_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    clue = w["clue"]; suspect = w["suspect"]
    location = w["location"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
THE CASE OF THE {adj1.upper()} {noun1.upper()}

Detective {name} had seen {number} strange cases. Nothing
prepared them for this.

The {noun1} was gone. In its place: a single {clue}.

"{excl}," said {name}, examining it carefully. "Someone
tried to {verb1} the evidence. And they almost succeeded."

All signs pointed to {suspect}, last seen near the {adj2}
{location}. But something didn't add up. Why would {suspect}
leave a {clue}? Why {verb2} all the way to {place} just to
steal a {noun1}?

{name} found the answer inside the old {noun2}.

The truth was more {adj1} than anyone expected.
{suspect} didn't take the {noun1}. The {noun1} was never there.
It had always been a {clue}. The real mystery was {place} itself.

Case closed. More questions opened.
"""

    t2 = f"""
{number} SUSPECTS. ONE {noun1.upper()}. NO ANSWERS.

The {adj1} {noun1} disappeared from {place} on a {adj2} evening.
{name} was called in. These are their notes:

SUSPECT 1 — {suspect}
  Last seen: {location}
  Was trying to: {verb1}
  Had on them: a {clue}
  Alibi: "I was {verb2}ing near the {noun2}. Ask anyone."
  Verdict: suspicious. Very suspicious.

SUSPECT 2 — The {noun2}
  This is an object. {name} included it anyway.
  The {noun2} knows what it did.

CONCLUSION:
  "{excl}!" said {name}, finally understanding.
  The {clue} was never a clue. It was a message.
  The message said: stop looking for the {noun1}.
  {name} did not stop looking for the {noun1}.

  The case remains open.
"""
    return random.choice([t1, t2])


def build_scifi_story(w):
    name = w["name"]; place = w["place"]
    noun1 = w["noun1"]; noun2 = w["noun2"]
    verb1 = w["verb1"]; verb2 = w["verb2"]
    adj1 = w["adjective1"]; adj2 = w["adjective2"]
    planet = w["planet"]; gadget = w["gadget"]
    alien = w["alien"]; number = w["number"]
    excl = w["exclamation"]

    t1 = f"""
TRANSMISSION FROM {planet.upper()} — YEAR {number}

Commander {name} adjusted the {gadget} and stared out at
{planet}. It looked {adj1}. It felt {adj2}. It smelled
inexplicably of {noun1}.

The {alien} ambassador approached.

"{excl}," it said. This was, apparently, a formal greeting.

{name} had trained for first contact. None of the training
covered this. None of it mentioned the {noun2}, or why the
{alien} kept trying to {verb1} it, or why doing so caused
the entire surface of {planet} to {verb2} gently.

"We come from {place}," said {name}, attempting diplomacy.

The {alien} tilted its {adj1} head.
"We know," it said. "We have been watching {place} for
{number} years. We have one question."

"Ask," said {name}.

"Why do you {verb2}?"

{name} thought about this for a long time.
"We don't know," they said finally. "We just do."

The {alien} nodded. "We respect this."

First contact was declared a success.
"""

    t2 = f"""
THE {adj1.upper()} {alien.upper()} PROBLEM

Log Entry — Day {number} aboard the {noun2}:

The {gadget} is broken again. {name} tried to {verb1} it
back to life using a {noun1} and a {adj2} attitude. Neither
helped. We are now {verb2}ing through {planet}'s atmosphere
with no instruments and one very opinionated {alien} co-pilot.

The {alien} keeps insisting that {place} is "cosmically
{adj1}" and that we should {verb1} toward the {adj2} sector.
I asked what that means. It made a sound. I have no category
for that sound.

Current status:
  - {gadget}: still broken
  - {noun1}: missing (the {alien} "borrowed" it)
  - Morale: {adj2} but holding
  - {place}: allegedly visible from here, which is either
    reassuring or deeply alarming

"{excl}!" I just found the {noun1}. It was inside the {noun2}.
The {alien} is pretending it doesn't know how it got there.

Signing off, Commander {name}.
Somewhere near {planet}. Probably.
"""
    return random.choice([t1, t2])


# ----------------------------------------------------------------
# STORY GENERATION ROUTER
# ----------------------------------------------------------------

STORY_BUILDERS = {
    "Comedy":    build_comedy_story,
    "Horror":    build_horror_story,
    "Romance":   build_romance_story,
    "Adventure": build_adventure_story,
    "Mystery":   build_mystery_story,
    "Sci-Fi":    build_scifi_story,
}


def extract_title(story, name, genre):
    """Pull the first non-empty line as the story title."""
    for line in story.strip().splitlines():
        line = line.strip()
        if line:
            return line.title()
    return f"{name}'s {genre} Story"


# ----------------------------------------------------------------
# DASHBOARD
# ----------------------------------------------------------------

def show_dashboard(history):
    header("Dashboard")

    total = len(history)
    saved = sum(1 for s in history if s["saved"])

    # Count by genre
    genre_counts = {}
    for s in history:
        g = s["genre"]
        genre_counts[g] = genre_counts.get(g, 0) + 1

    fav = max(genre_counts, key=genre_counts.get) if genre_counts else "None yet"

    # Stats row
    print(f"  Stories generated : {total}")
    print(f"  Stories saved     : {saved}")
    print(f"  Favourite genre   : {fav}")
    print(f"  Genres available  : {len(GENRES)}")
    print()
    divider()
    print()

    # Genre breakdown bar chart
    if genre_counts:
        print("  Genre activity\n")
        max_count = max(genre_counts.values())
        for g_name, count in sorted(genre_counts.items(), key=lambda x: -x[1]):
            bar_len = int((count / max_count) * 28)
            bar = "█" * bar_len
            print(f"  {g_name:<12} {bar:<28} {count}")
        print()
        divider()
        print()

    # Recent stories
    if history:
        print("  Recent stories\n")
        for entry in history[:5]:
            saved_tag = "[saved]" if entry["saved"] else ""
            print(f"  {entry['id']:>2}. {entry['title'][:38]:<40} {entry['genre']:<10} {saved_tag}")
            print(f"       {entry['date']}")
            print()
    else:
        print("  No stories yet — go generate one!\n")

    print()
    input("  Press Enter to return to the main menu...")


# ----------------------------------------------------------------
# GENERATE STORY FLOW
# ----------------------------------------------------------------

def generate_story_flow(history):
    header("Generate a Story")

    # Show genre menu
    print("  Pick a genre:\n")
    for key, genre in GENRES.items():
        print(f"  {key}. {genre['emoji']}  {genre['name']:<12}  —  {genre['desc']}")
    print()

    choice = ask_choice("Enter genre number (1–6)", [str(i) for i in range(1, 7)])
    genre = GENRES[choice]
    genre_name = genre["name"]

    header(f"Generate — {genre_name}")

    # Collect words
    inputs = get_inputs_for_genre(genre_name)

    # Build story
    print()
    divider()
    slow_print("\n  Building your story", delay=0.05)
    for _ in range(3):
        time.sleep(0.4)
        print("  .", end="", flush=True)
    time.sleep(0.5)

    story = STORY_BUILDERS[genre_name](inputs)
    title = extract_title(story, inputs["name"], genre_name)

    # Dramatic reveal
    clear()
    divider("═")
    print(f"  {title}")
    divider("═")
    print_dramatic(story)
    divider()

    # Save prompt
    print()
    save = ask_choice("Save this story? (y/n)", ["y", "n"])
    entry = add_to_history(history, title, genre_name, story, saved=(save == "y"))

    if save == "y":
        print(f"\n  Story saved! (ID #{entry['id']})")
    else:
        print(f"\n  Story added to history but not saved. (ID #{entry['id']})")

    time.sleep(1.2)
    input("\n  Press Enter to return to the main menu...")


# ----------------------------------------------------------------
# HISTORY VIEW
# ----------------------------------------------------------------

def show_history(history):
    header("Story History")

    if not history:
        print("  No stories yet! Go generate one first.\n")
        input("  Press Enter to go back...")
        return

    # List all stories
    print(f"  {'ID':<4} {'Title':<42} {'Genre':<12} {'Saved'}")
    divider()
    for entry in history:
        saved_tag = "Yes" if entry["saved"] else "No"
        print(f"  {entry['id']:<4} {entry['title'][:40]:<42} {entry['genre']:<12} {saved_tag}")
    print()
    divider()
    print()

    # Actions
    print("  Options:")
    print("  R — Read a story")
    print("  T — Toggle save/unsave a story")
    print("  D — Delete a story")
    print("  B — Back to main menu")
    print()

    action = ask_choice("Choose an option (r/t/d/b)", ["r", "t", "d", "b"])

    if action == "b":
        return

    if action in ["r", "t", "d"]:
        try:
            story_id = int(ask("Enter story ID"))
            entry = next((e for e in history if e["id"] == story_id), None)
            if not entry:
                print(f"\n  Story #{story_id} not found.")
                time.sleep(1.2)
                return
        except ValueError:
            print("\n  Invalid ID.")
            time.sleep(1.2)
            return

        if action == "r":
            clear()
            divider("═")
            print(f"  {entry['title']}")
            print(f"  Genre: {entry['genre']}  ·  {entry['date']}")
            divider("═")
            print(entry["story"])
            divider()
            input("\n  Press Enter to go back...")

        elif action == "t":
            entry["saved"] = not entry["saved"]
            save_history(history)
            status = "saved" if entry["saved"] else "unsaved"
            print(f"\n  Story #{story_id} is now {status}.")
            time.sleep(1.2)

        elif action == "d":
            confirm = ask_choice(f"Delete story #{story_id}? This cannot be undone. (y/n)", ["y", "n"])
            if confirm == "y":
                history[:] = [e for e in history if e["id"] != story_id]
                save_history(history)
                print(f"\n  Story #{story_id} deleted.")
            else:
                print("\n  Deletion cancelled.")
            time.sleep(1.2)


# ----------------------------------------------------------------
# SAVED STORIES VIEW
# ----------------------------------------------------------------

def show_saved(history):
    header("Saved Stories")

    saved = [e for e in history if e["saved"]]

    if not saved:
        print("  No saved stories yet.")
        print("  Generate a story and choose to save it!\n")
        input("  Press Enter to go back...")
        return

    print(f"  You have {len(saved)} saved {'story' if len(saved) == 1 else 'stories'}.\n")
    for entry in saved:
        print(f"  #{entry['id']}  {entry['title']}")
        print(f"       {entry['genre']}  ·  {entry['date']}\n")

    divider()
    print()
    read = ask_choice("Read a saved story? (y/n)", ["y", "n"])
    if read == "y":
        try:
            story_id = int(ask("Enter story ID"))
            entry = next((e for e in saved if e["id"] == story_id), None)
            if entry:
                clear()
                divider("═")
                print(f"  {entry['title']}")
                print(f"  Genre: {entry['genre']}  ·  {entry['date']}")
                divider("═")
                print(entry["story"])
                divider()
            else:
                print(f"\n  Story #{story_id} not found in saved stories.")
        except ValueError:
            print("\n  Invalid ID.")

    input("\n  Press Enter to go back...")


# ----------------------------------------------------------------
# ABOUT SCREEN
# ----------------------------------------------------------------

def show_about():
    header("About TaleWeaver")
    print("  TaleWeaver — Mad Libs Story Generator")
    print("  Version 2.0")
    print()
    print("  Built with Python (standard library only)")
    print("  No installation required beyond Python 3.x")
    print()
    divider()
    print()
    print("  Features:")
    print("  - 6 genres: Comedy, Horror, Romance,")
    print("    Adventure, Mystery, Sci-Fi")
    print("  - 2 unique templates per genre (12 total)")
    print("  - Dramatic word-by-word story reveal")
    print("  - Story history saved to JSON file")
    print("  - Save, unsave, read, and delete stories")
    print("  - Dashboard with genre activity chart")
    print()
    divider()
    print()
    print("  Python concepts used:")
    print("  - Functions and modular design")
    print("  - Dictionaries and lists")
    print("  - f-strings and string formatting")
    print("  - File I/O with JSON")
    print("  - datetime for timestamps")
    print("  - time.sleep() for dramatic effects")
    print("  - os.system() for screen clearing")
    print()
    input("  Press Enter to go back...")


# ----------------------------------------------------------------
# MAIN MENU
# ----------------------------------------------------------------

def main_menu():
    options = {
        "1": "Generate a story",
        "2": "Dashboard",
        "3": "Story history",
        "4": "Saved stories",
        "5": "About",
        "6": "Quit",
    }
    return options


def main():
    history = load_history()

    while True:
        header("Main Menu")
        options = main_menu()

        for key, label in options.items():
            print(f"  {key}.  {label}")

        print()
        choice = ask_choice("Choose an option (1–6)", list(options.keys()))

        if choice == "1":
            generate_story_flow(history)
        elif choice == "2":
            show_dashboard(history)
        elif choice == "3":
            show_history(history)
        elif choice == "4":
            show_saved(history)
        elif choice == "5":
            show_about()
        elif choice == "6":
            clear()
            slow_print("\n  Thanks for using TaleWeaver!", delay=0.04)
            slow_print("  May your stories always be legendary.\n", delay=0.04)
            time.sleep(0.5)
            break


# ----------------------------------------------------------------
# ENTRY POINT
# ----------------------------------------------------------------

if __name__ == "__main__":
    main()