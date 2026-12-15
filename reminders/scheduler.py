import time

REMINDER_HOURS = 24


def due_links(db, now=None):
    now = now or time.time()
    cutoff = now + REMINDER_HOURS * 3600
    return db.query(
        "SELECT * FROM share_links WHERE expires_at <= ?", (cutoff,)
    )


def send_reminders(db, mailer, now=None):
    for link in due_links(db, now):
        for person in link["shared_with"]:
            mailer.send(person, "Link expiring", link["name"])
        mailer.send("admin@example.test", "Reminder sent", link["name"])
