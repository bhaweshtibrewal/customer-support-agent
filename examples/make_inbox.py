#!/usr/bin/env python3
"""Write an invented mailbox (a one-person app that sends invoices for music teachers). Usage: make_inbox.py FILE"""
import datetime
import email.message
import email.utils
import mailbox
import os
import sys

AT = "@"
ME = "ida" + AT + "notenrechnung.example"
START = datetime.datetime(2026, 11, 2, 9, 0, tzinfo=datetime.timezone.utc)
CANCEL = "You can cancel under Settings, Plan, Cancel at any time. "
KEEP = "After that your invoices stay readable for {n} days."
LOGO = "Upload your logo as a PNG under Settings, Invoice. The guide with pictures is here: https://notenrechnung.example/help/logo"
VAT = "Set the switch to small business and the invoice shows no VAT."
# day, sender, subject, hours until the answer (None: never), the answer
TALKS = [
    (0, "anna", "How do I cancel?", 3, CANCEL + KEEP.format(n=30)), (2, "bo", "Logo on the invoice", 5, LOGO),
    (4, "cem", "VAT question", 20, VAT), (6, "dana", "Stop my plan", 2, CANCEL + KEEP.format(n=30)),
    (9, "eli", "My logo", 26, LOGO), (12, "fay", "Invoice 2026-114 shows the wrong month", None, ""),
    (14, "gus", "cancel please", 4, "You can cancel at any time under Settings, Plan, Cancel. " + KEEP.format(n=90)),
    (17, "hana", "Can the invoice have no VAT?", 7, VAT), (21, "ivo", "Where does my logo go", 3, LOGO),
    (25, "jo", "Two teachers in one account?", None, ""), (28, "kim", "Cancelling", 6, CANCEL + KEEP.format(n=30)),
    (30, "lea", "no VAT", 9, VAT), (33, "max", "Logo is blurry", 70, "I looked at yours and it was only 80 pixels wide. " + LOGO),
    (36, "nora", "Delete my data please", None, ""), (39, "omar", "Thank you!", 1, "That is lovely to read, thank you very much."),
]


def mail(box, sender, to, subject, when, text, ident, up=None, **more):
    m = mailbox.mboxMessage(email.message.EmailMessage())
    number = str(17 * 10 ** 17 + len(box))  # the three lines Google Takeout writes above each mail
    m.set_from(f"{number}@xxx {when:%a %b %d %H:%M:%S +0000 %Y}")
    m["X-GM-THRID"], m["X-Gmail-Labels"] = number, "Sent" if sender == ME else "Inbox"
    m["From"], m["To"], m["Subject"], m["Date"], m["Message-ID"] = sender, to, subject, email.utils.format_datetime(when), ident
    if up:
        m["In-Reply-To"] = m["References"] = up
    for k, v in more.items():
        m[k.replace("_", "-")] = v
    m.set_payload(text, "utf-8")
    box.add(m)


def make(path):
    if os.path.exists(path):
        sys.exit(f"make_inbox: {path} exists already")
    box = mailbox.mbox(path)
    for n, (day, who, subject, hours, answer) in enumerate(TALKS):
        when, them = START + datetime.timedelta(days=day), who + AT + "schule.example"
        first = f"<q{n}{AT}schule.example>"
        mail(box, them, ME, subject, when, f"Hello Ida,\n\n{subject}\n\n{who.title()}", first)
        if hours is not None:
            quoted = f"\n\nOn {when:%d %B} {who.title()} wrote:\n> Hello Ida,\n> {subject}\n"
            mail(box, ME, them, "Re: " + subject, when + datetime.timedelta(hours=hours),
                 f"Hi {who.title()},\n\n{answer}\n\nBest wishes from Ida at the small invoice app" + quoted, f"<a{n}{AT}notenrechnung.example>", first)
    mail(box, "news" + AT + "shop.example", ME, "Winter sale", START, "Buy now", f"<n1{AT}shop.example>", List_Unsubscribe="<https://shop.example/u>")
    box.flush()
    box.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: make_inbox.py FILE")
    make(sys.argv[1])
    print(sys.argv[1], "written: an invented mailbox. Your address in it:", ME)
