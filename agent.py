    messages = [
        dict(sender="jobs@example.org", subject="Interview invitation",
             body="Can you meet Tuesday at 10 AM? Please confirm by Monday."),
        dict(sender="shop@example.org", subject="Weekly deals", body="Sale today"),
    ]
    def sample_summary(mail, style):
        return "Interview proposed for Tuesday at 10 AM.", ["Confirm by Monday."]

    print("Offline demo | Simulated summary")
    print(digest(messages, cfg, sample_summary))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--demo", action="store_true", help="Run offline with sample data")
    modes.add_argument("--send", action="store_true", help="Ask to send after preview")
    args = parser.parse_args()
    if args.demo:
        demo()
        return
    path = ROOT / "config.json"
    if not path.exists():
        raise SystemExit("Create config.json from config.example.json or use --demo.")
    cfg = json.loads(path.read_text(encoding="utf-8"))
    validate(cfg)
    if cfg["my_email"].lower() == "your.email@gmail.com":
        raise SystemExit("Replace the example my_email in your private config.json.")
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    api = gmail()
    report = digest(inbox(api, cfg["max_emails"]), cfg)
    print(report or "No matching messages.")
    if report and args.send:
        send(api, cfg["my_email"], report)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, ImportError) as error:
        raise SystemExit(str(error)) from None
