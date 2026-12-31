"""inbox_answers.py on the invented mailbox and on hard inputs."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ia = load("inbox_answers", ROOT / "skills/customer-support-agent/scripts/inbox_answers.py")
mk = load("make_inbox", ROOT / "examples/make_inbox.py")
AT = "@"
ME = "me" + AT + "a.example"


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = ia.main([str(a) for a in args])
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue() + err.getvalue()


def box(folder, *mails, name="x.mbox"):
    """mails: (sender, date, subject, text, id, answers-to, extra header lines)"""
    raw = ""
    for sender, date, subject, text, ident, up, more in mails:
        raw += f"From x Mon Jan  1 00:00:00 2026\nFrom: {sender}\nDate: {date}\nSubject: {subject}\nMessage-ID: {ident}\n"
        raw += (f"In-Reply-To: {up}\n" if up else "") + more + f"\n{text}\n\n"
    path = pathlib.Path(folder, name)
    path.write_text(raw, encoding="utf-8")
    return path


def day(n):
    return f"{n:02d} Dec 2026 10:00:00 +0000"


def test_invented_mailbox():
    with tempfile.TemporaryDirectory() as d:
        p, bank = pathlib.Path(d, "ida.mbox"), pathlib.Path(d, "bank.md")
        mk.make(str(p))
        code, text = run(p, "--me", mk.ME.upper(), "--save", bank)
        saved = bank.read_text(encoding="utf-8")
        again = run(p, "--me", mk.ME, "--save", bank)
    assert code == 1 and "NO ANSWER YET: 3" in text and "MORE: 3" in text and "DIFFERENT NUMBERS: 1" in text, text
    assert "30: in 3" in text and "90: in 1" in text and "1 automatic" in text
    assert "schule.example" not in saved and "nora" + AT not in text and saved.count("Approved: no") == 3
    assert "Best wishes" not in text  # the signature is no answer
    assert again[0] == 2 and "nothing is overwritten" in again[1]


def test_no_mail_from_me_is_not_all_good():
    with tempfile.TemporaryDirectory() as d:
        p = box(d, ("bo" + AT + "b.example", day(1), "Hi", "Is it open?", "<1>", "", ""))
        code, text = run(p, "--me", ME)
    assert code == 2 and "none of these mails is from you" in text


def test_threads_quotes_and_later_question():
    bo = "Bo <bo" + AT + "b.example>"
    with tempfile.TemporaryDirectory() as d:
        p = box(d, (bo, day(1), "Hi", "Is it open?", "<1>", "", ""), (ME, day(2), "Re: Hi", "Yes it is.\n\nBo wrote:\n> Is it open?", "<2>", "<1>", ""),
                (bo, day(3), "Re: Hi", "And on Sunday?", "<3>", "<2>", ""), (bo, "nonsense", "x", "y", "<4>", "", ""))
        code, text = run(p, "--me", ME)
        assert code == 1 and "NO ANSWER YET: 1" in text and "(you wrote before)" in text and "1 without a date" in text, text
        p = box(d, (bo, day(1), "Hi", "Is it open?", "<1>", "", ""), (ME, day(2), "Re: Hi", "Yes.", "<2>", "<1>", ""), name="y.mbox")
        assert run(p, "--me", ME)[0] == 0


def test_encoded_subject_and_number_masked():
    with tempfile.TemporaryDirectory() as d:
        p = box(d, ("c" + AT + "c.example", day(1), "=?utf-8?q?R=C3=BCckruf_+49_151_2345?= 678 90", "?", "<1>", "", ""),
                (ME, day(1), "note", "just a note to myself", "<2>", "", ""))
        text = run(p, "--me", ME)[1]
    assert "Rückruf" in text and "2345" not in text, text


def test_pasted_replies_in_any_language():
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d, "r.txt")
        p.write_text("\n---\n".join(["Hallo Eva,\nSie können jederzeit unter Einstellungen kündigen, Frist 14 Tage.\nGruß",
                                     "Hallo Udo,\nSie können jederzeit unter Einstellungen kündigen, Frist 30 Tage.",
                                     "Sie können unter Einstellungen jederzeit kündigen, Frist 14 Tage.",
                                     "「設定」からいつでも解約できます、期限は14日です。", "「設定」からいつでも解約できます、期限は30日です。",
                                     "「設定」からいつでも解約できます、期限は14日です。"]), encoding="utf-8-sig")
        code, text = run("--text", p)
    assert code == 1 and "MORE: 2" in text and "DIFFERENT NUMBERS: 2" in text and "Eva" not in text, text


def test_bad_input():
    with tempfile.TemporaryDirectory() as d:
        empty, csv = pathlib.Path(d, "e.mbox"), pathlib.Path(d, "c.mbox")
        empty.write_text("")
        csv.write_text("date,from\n")
        for p in (empty, csv, pathlib.Path(d, "gone.mbox"), pathlib.Path(d)):
            assert run(p, "--me", ME)[0] == 2, p
        assert run(empty)[0] == 2 and run()[0] == 2 and run("--text", empty)[0] == 2
        only_news = box(d, ("no-reply" + AT + "s.example", day(1), "Sale", "Buy", "<1>", "", ""), name="n.mbox")
        assert run(only_news, "--me", ME)[0] == 2


def test_thousands_and_prices_count_as_different():
    a = ia.numbers("The team plan costs 1,234.50 a month")
    assert a == ("1,234.50",) and ia.numbers("The team plan costs 1,134.50 a month") != a
