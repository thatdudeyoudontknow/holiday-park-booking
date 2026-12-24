<img src="images/banner.svg" alt="holiday-park-booking" width="100%">

### A booking website for a holiday park that does not exist, with accounts, bookings and an admin page.

**Status:** Finished. First-year web project, made with a team.

## Run it

```bash
pip install -r requirements.txt
python seed.py admin@example.com a-good-password
python app.py
```

Open http://localhost:5000. The pages are in Dutch. The photos are replaced by drawings, because I could not check who owns the originals.

## What it can do

- Make an account, book a tent, change or cancel it
- Checks the dates: at least a week ahead and at least one night
- Prints a booking
- An admin page to change bookings and tents

## What is still open

- Two people can book the same tent on the same dates
- A password reset shows the link on the screen instead of mailing it, so do not put this online

---

<sub>Made by [thatdudeyoudontknow](https://github.com/thatdudeyoudontknow)</sub>
