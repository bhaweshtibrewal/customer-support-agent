#!/usr/bin/env python3
"""Read an exported mailbox and find: who still waits for you and which answers you type again and again. Also where two
customers got different numbers for the same question.

    python3 inbox_answers.py mail.mbox --me ADDRESS[,SECOND]       everything
    python3 inbox_answers.py mail.mbox --me ADDRESS --save answers-draft.md
    python3 inbox_answers.py --text replies.txt                    only your replies, pasted, with a line --- between them

  --days N   how far back to look, counted from the newest mail in the file (default 90)
  --times N  an answer counts as repeated from N conversations on (default 3)

Export with sent AND received mail: Gmail with Google Takeout, Apple Mail with Mailbox > Export Mailbox, Thunderbird's own files.
It only reads. No network. Senders, long numbers and mail addresses are masked in what it prints and saves. Names inside your
sentences are not: read the draft before you share it. A link in the draft is cut at its ? because what follows can be private.
A mail dated later than tomorrow counts as one without a date.
It does not see: chat, phone, attachments or whether an answer was right. Nor a reply sent from an address you did not name.
Exit 0: read. Exit 1: somebody waits or numbers differ. Exit 2: nothing was read.
"""
import argparse
import collections
import datetime
import email.errors
import email.header
import email.utils
import html
import mailbox
import os
import re
import sys

MAIL = re.compile(r"[\w.+-]{1,64}(?:@|%40)[\w-]{1,63}(?:\.[\w-]{1,63})+")
LINK = re.compile(r"https?://[^\s<>\")\]]+")
LONG = re.compile(r"\+?\d[\d ()/-]{5,}\d")
NUM = re.compile(r"\d+(?:[.,]\d+)*")
FROM_LINE = re.compile(r"\s*(?:From|Von|De|Da|Van|Od|Fra|Från)\s*:\s")
UTC = datetime.timezone.utc


def die(text):
    print("inbox_answers: " + text, file=sys.stderr)
    raise SystemExit(2)


def clean(text):
    """One line without hidden characters or terminal codes, so a stranger's subject cannot write lines of this report."""
    return "".join(c for c in " ".join(text.split()) if c.isprintable())


def plain(value):
    value = str(value or "")[:5000]
    try:
        return clean(str(email.header.make_header(email.header.decode_header(value))))
    except (ValueError, LookupError, email.errors.MessageError):
        return clean(value)


def mask(text):
    return LONG.sub("[number]", MAIL.sub("[address]", clean(text)))


def quote_head(line):
    """Does the quoted mail begin here? -- Original message --, a long ____ or From: ..."""
    mark = line.strip()
    return (len(mark) > 3 and mark.startswith("--") and mark.endswith("--")) or (len(mark) > 7 and not mark.strip("_")) or bool(FROM_LINE.match(line))


def without_blocks(text, names):
    """The page without comments and without these elements. It is read once from start to end, so a page full of
    openings that never end costs no extra time. One without an end stays in."""
    out, at, endless = [], 0, set()
    for m in re.finditer(rf"(?i)<({names})\b|<!--", text):
        kind = (m.group(1) or "").lower()
        if m.start() < at or kind in endless:
            continue
        end = re.compile(rf"(?i)</{kind}\s*>" if kind else "-->").search(text, m.end())
        if end:
            out += [text[at:m.start()], " "]
            at = end.end()
        else:
            endless.add(kind)
    return "".join(out) + text[at:]


def replace_tags(pattern, new, text):
    """re.sub for tags. Nothing after the last > can be a tag, so that part is not searched."""
    end = text.rfind(">") + 1
    return re.sub(pattern, new, text[:end]) + text[end:]


def body(msg):
    best = ""
    for part in msg.walk():
        if part.is_multipart() or part.get_filename():
            continue
        kind = part.get_content_type()
        if kind not in ("text/plain", "text/html"):
            continue
        raw = part.get_payload(decode=True) or b""
        try:
            text = raw.decode(part.get_content_charset() or "utf-8", "replace")
        except (LookupError, ValueError):
            text = raw.decode("utf-8", "replace")
        if kind == "text/plain" and text.strip():
            return text
        text = without_blocks(text, "style|script|blockquote")
        best = best or html.unescape(replace_tags(r"<[^>]+>", " ", replace_tags(r"(?i)<(br|/p|/div|/li)[^>]*>", "\n", text)))
    return best


def own_words(text):
    """The part this person typed: everything before the quoted mail and the signature mark."""
    keep = []
    for line in text.replace("\r", "").split("\n"):
        if line.startswith(">") or quote_head(line):
            while keep and (not keep[-1].strip() or keep[-1].rstrip().endswith(":")):  # "On Monday Anna wrote:"
                keep.pop()
            break
        if line.rstrip() == "--":
            break
        keep.append(line)
    return "\n".join(keep)


def sentences(text):
    """Sentences as they were typed. A greeting line is left out: it holds the name."""
    joined = []
    for block in re.split(r"\n\s*\n", text):
        lines = [x.strip() for x in block.split("\n") if x.strip()]
        if lines and len(lines[0].split()) <= 4 and lines[0][-1] in ",!:" and not LINK.search(lines[0]):
            lines = lines[1:]
        joined += [re.sub(r"^\W*[-*•]\s+", "", s) for s in re.split(r"(?<=[.!?])\s+|(?<=[。！？।])", " ".join(lines))]
    return [s.strip() for s in joined if len(s.split()) >= 5 or (len(s) >= 12 and len(s.split()) <= 2 and not s.isascii())]


def bag(sentence):
    text = NUM.sub("#", LINK.sub("", sentence.lower()))
    found = re.findall(r"[^\W\d_]+|#", text)
    if len(found) <= 2:  # a script without spaces: compare letter pairs
        text = "".join(found)
        return frozenset(text[i:i + 2] for i in range(len(text) - 1))
    return frozenset(found)


def numbers(sentence):
    return tuple(n for n in NUM.findall(LONG.sub("", LINK.sub("", MAIL.sub("", sentence)))) if sum(c.isdigit() for c in n) <= 7)


def groups(mails):
    """Sentences with (nearly) the same words, over all replies: list of {bag, uses: [(conversation, day, sentence)]}."""
    out, index = [], collections.defaultdict(set)
    common = collections.Counter(w for m in mails for s in m["say"] for w in bag(s))
    for m in mails:
        for s in m["say"]:
            b = bag(s)
            if not b:
                continue
            rare = sorted(b, key=lambda w: (common[w], w))[:max(3, len(b) // 3)]
            best, score = None, 0.7
            for i in {i for w in rare for i in index[w]}:
                like = len(b & out[i]["bag"]) / len(b | out[i]["bag"])
                if like >= score:
                    best, score = i, like
            if best is None:
                best = len(out)
                out.append({"bag": b, "uses": []})
                for w in b:
                    index[w].add(best)
            out[best]["uses"].append((m["thread"], m["day"], s))
    return out


def answers(mails, times):
    """Repeated sentences, put together when they come in the same mails."""
    every = len({m["thread"] for m in mails})
    kept = []
    for g in groups(mails):
        where = {t for t, _, _ in g["uses"]}
        if len(where) >= times and not (every >= 6 and len(where) > 0.6 * every):  # in most mails: a signature
            kept.append({"where": where, "lines": [g]})
    kept.sort(key=lambda k: -len(k["where"]))
    done = []
    for k in kept:
        for d in done:
            if len(k["where"] & d["where"]) / len(k["where"] | d["where"]) >= 0.5:
                d["lines"] += k["lines"]
                break
        else:
            done.append(k)
    return done


def read_one(msg, me):
    """The mail as we need it, or why it is left out: 'automatic' or 'undated'."""
    head = lambda name: str(msg.get(name) or "")[:100_000]  # noqa: E731
    sender = email.utils.parseaddr(plain(msg.get("From")))[1].lower()
    mine = sender in me
    auto = (head("Auto-Submitted") or "no").lower() != "no" or head("List-Unsubscribe") or \
        head("Precedence").lower() in ("bulk", "list", "junk") or re.search(r"no-?reply|donotreply|mailer-daemon", sender)
    if auto and not mine:
        return "automatic"
    try:
        when = email.utils.parsedate_to_datetime(head("Date"))
        when = when.replace(tzinfo=UTC) if when.tzinfo is None else when.astimezone(UTC)
    except (TypeError, ValueError, IndexError, OverflowError):
        return "undated"
    if when > datetime.datetime.now(UTC) + datetime.timedelta(days=1):  # one such mail would push all others out of the last 90 days
        return "undated"
    links = re.findall(r"<[^<>]+>", head("References") + " " + head("In-Reply-To"))
    return {"id": head("Message-ID").strip(), "mine": mine, "who": sender, "when": when, "day": when.date().isoformat(), "up": links,
            "google": head("X-GM-THRID"), "subject": plain(msg.get("Subject")), "text": own_words(body(msg))}


def read_boxes(paths, me, days):
    seen, mails, count = set(), [], collections.Counter()
    for path in paths:
        if os.path.isdir(path) and os.path.isfile(os.path.join(path, "mbox")):
            path = os.path.join(path, "mbox")  # what Apple Mail exports
        if not os.path.isfile(path):
            die(f"no such file: {path}")
        with open(path, "rb") as handle:
            if handle.read(5) != b"From ":
                die(f"{path} is not a mailbox in mbox format (its first line must start with 'From ')")
        box = mailbox.mbox(path, create=False)
        for key in box.iterkeys():
            try:
                msg = box[key]
                ident = str(msg.get("Message-ID") or "").strip()
                got = "double" if ident and ident in seen else read_one(msg, me)
                seen.add(ident)
            except Exception:  # noqa: BLE001 - one broken mail must not hide all the others. It is counted
                got = "broken"
            if isinstance(got, str):
                count[got] += 1
            else:
                mails.append(got)
        box.close()
    skipped, undated = count["automatic"], count["undated"]
    if count["broken"]:
        print(f"NOT READ: {count['broken']} broken mails. Look at them yourself.")
    if not mails:
        die(f"no mail of a person was found ({skipped} automatic ones, {undated} without a readable date)")
    newest = max(m["when"] for m in mails)
    parent = {}

    def root(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for n, m in enumerate(mails):
        me_key = m["id"] or f"no-id-{n}"
        for other in m["up"] + ([m["google"]] if m["google"] else []):
            parent[root(me_key)] = root(other)
        m["key"] = me_key
    for m in mails:
        m["thread"] = root(m["key"])
        m["say"] = sentences(m["text"])
    mails.sort(key=lambda m: m["when"])
    recent = [m for m in mails if (newest - m["when"]).days <= days]
    return recent, newest, skipped, undated


def hide(address):
    name, _, home = address.partition("@")
    return f"{name[:1]}***@{home}" if home else "unknown"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("boxes", nargs="*")
    ap.add_argument("--me", default="")
    ap.add_argument("--text")
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--times", type=int, default=3)
    ap.add_argument("--save")
    args = ap.parse_args(argv)
    if args.save and os.path.exists(args.save):
        die(f"{args.save} exists already. Give another name, nothing is overwritten")
    if args.times < 2 or args.days < 1:
        die("--times must be 2 or more and --days 1 or more")
    trouble = False
    if args.text:
        try:
            with open(args.text, encoding="utf-8-sig") as handle:
                parts = [p for p in re.split(r"(?m)^\s*-{3,}\s*$", handle.read()) if p.strip()]
        except (OSError, UnicodeDecodeError) as err:
            die(f"{args.text} could not be read: {type(err).__name__}")
        if len(parts) < 2:
            die("fewer than 2 replies found. Put a line with --- between them")
        mine = [{"thread": i, "day": "", "say": sentences(own_words(p))} for i, p in enumerate(parts)]
        print(f"{len(mine)} pasted replies read. Who waits cannot be seen from replies alone.")
    else:
        me = {a.strip().lower() for a in args.me.split(",") if a.strip()}
        if not args.boxes or not me:
            die("give the mailbox file and your own address with --me")
        mails, newest, skipped, undated = read_boxes(args.boxes, me, args.days)
        mine = [m for m in mails if m["mine"]]
        print(f"{len(mails)} mails of people in {args.days} days up to {newest.date()}: {len(mine)} from you. Left out: {skipped} automatic, {undated} without a date.")
        if not mine:
            die("none of these mails is from you. Check --me, or export the sent mail too")
        talks = collections.defaultdict(list)
        for m in mails:
            talks[m["thread"]].append(m)
        waiting, took = [], []
        for talk in talks.values():
            asked = None
            for m in talk:
                if m["mine"]:
                    if asked:
                        took.append((m["when"] - asked["when"]).total_seconds() / 3600)
                    asked = None
                else:
                    asked = asked or m
            if asked:
                waiting.append((asked, any(m["mine"] for m in talk)))
        waiting.sort(key=lambda w: w[0]["when"])
        if took:
            took.sort()
            print(f"You answered {len(took)} times: half of them within {took[len(took) // 2]:.0f} hours, the slowest after {took[-1] / 24:.1f} days.")
        print(f"\nNO ANSWER YET: {len(waiting)}")
        for m, known in waiting:
            print(f"  {(newest - m['when']).days:>3} days  {m['day']}  {hide(m['who'])}  \"{mask(m['subject'])[:60]}\"" + ("  (you wrote before)" if known else ""))
        trouble = bool(waiting)
    found = answers(mine, args.times)
    print(f"\nANSWERS YOU TYPED {args.times} TIMES OR MORE: {len(found)}")
    draft, differ = [], []
    for n, a in enumerate(found, 1):
        lines, links = [], collections.Counter()
        for g in a["lines"]:
            uses = sorted(g["uses"], key=lambda u: u[1])
            lines.append(mask(uses[-1][2]))
            links.update(mask(re.split(r"[?#]", x)[0].rstrip(".,;")) for _, _, s in uses for x in LINK.findall(s))
            sets = collections.defaultdict(list)
            for t, day, s in uses:
                sets[numbers(s)].append((t, day))
            if len(sets) > 1:
                differ.append((n, mask(uses[-1][2]), sets))
        link = links.most_common(1)[0][0] if links else "none in these replies"
        print(f"\n  {n}. in {len(a['where'])} conversations. Newest wording:\n     " + "\n     ".join(lines))
        draft.append(f"## {n}. <the question, in the customer's words>\n\nAnswer: {' '.join(lines)}\nLink: {link}\nTimes asked: {len(a['where'])}\nApproved: no\nNever say: <what you must not promise here>\n")
    print(f"\nSAME ANSWER, DIFFERENT NUMBERS: {len(differ)}")
    for n, line, sets in differ:
        print(f"  answer {n}: \"{line[:110]}\"")
        for nums, uses in sorted(sets.items(), key=lambda s: -len(s[1])):
            span = sorted({d for _, d in uses if d})
            print(f"     {', '.join(nums) or 'no number'}: in {len({t for t, _ in uses})}" + (f", last on {span[-1]}" if span else ""))
    if args.save and draft:
        with open(args.save, "x", encoding="utf-8") as handle:
            handle.write("# Answer bank, draft\n\nMade from your own sent replies. Check each one, then change Approved to yes.\n\n" + "\n".join(draft))
        print(f"\nDraft saved: {args.save}")
    return 1 if trouble or differ else 0


if __name__ == "__main__":
    sys.exit(main())
