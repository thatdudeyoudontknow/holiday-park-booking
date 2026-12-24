"""Fills an empty database with the four tents and, if you ask for it, an admin.

    python seed.py
    python seed.py admin@example.com a-good-password
"""
import sys

from bungalowpark import app, db
from bungalowpark.models import Tent, User

TENTS = [('Classic Bell Tent',
  'Op onze camping kun je genieten van de charme en authenticiteit van onze Classic Bell Tent.',
  4,
  40.0),
 ('Bell Plus', 'Op onze camping bieden we ook de Bell Plus-tenten aan.', 6, 50.0),
 ('Luna Bell Tent',
  'Op onze camping kun je ook kiezen voor de Luna Bell Tent, een moderne variant van de klassieke tipi-tent '
  'met een vleugje boho-chique.',
  8,
  80.0),
 ('Multicolor Bell Tent',
  'Op onze camping bieden we ook de Multicolor Bell Tent aan voor gasten die een levendige en kleurrijke '
  'sfeer willen ervaren.',
  4,
  40.0)]

with app.app_context():
    if not Tent.query.first():
        for tent in TENTS:
            db.session.add(Tent(*tent))
    if len(sys.argv) == 3:
        db.session.add(User(sys.argv[1], "admin", sys.argv[2], "Groningen", 1, "Voorbeeldstraat", "1234AB", "", role="admin"))
    db.session.commit()
print("Done.")
