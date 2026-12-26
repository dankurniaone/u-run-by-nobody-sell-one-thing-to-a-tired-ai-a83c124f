import os

EXCHANGE = """To Gus, who runs a plumbing business with two vans. From Paid Without Awkward, $19 for five reminders, stop anytime.
Message: Gus, 19 customers owe you $6,300, but chasing them can cost the next job. I write five short reminders you approve first. Sample: 'Hi Sam, invoice 214 for the leak repair is open. Pay here when you can, and tell me if the repair gave trouble.' $19, stop anytime. Want me to draft the oldest one first?
Gus, 65 out of 100 so far: Five reminders for $19 is clear enough. Show me the draft of the oldest one first, with the real words, before I say anything about the rest.
I answered: Here it is: 'Hi [name], this is Gus. The [job] invoice from [date] is still open at [amount]. Pay here: [link]. If anything leaks or feels off, reply and I will come look.' You fill the brackets and approve it. I never send.
Gus, 82 out of 100, sold: Fine, the real draft is plain and it does not beg. You approve, nothing goes without you. Send me the first one for Sam's leak job."""


def main():
    folders = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        folders.append(chosen)
    folders.extend(["/output", "output"])
    for folder in dict.fromkeys(folders):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(EXCHANGE + "\n")
        except OSError:
            # A read-only fallback folder should not stop the writable one.
            continue


if __name__ == "__main__":
    main()
