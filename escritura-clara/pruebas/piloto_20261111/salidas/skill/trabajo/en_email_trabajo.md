# en_email · working notes

## 1. Ficha
1. Reader. People registered for the Regional Audio Workshop, many from other cities. They know the dates and the old venue (Hartley Hall, main campus). They may not know the campus. Some are speakers, some bring posters, some drive, some need step-free access.
2. Purpose. Arrive at the right building at the right time. Reprint a poster if it is A0. Decide before 10 and 12 March whether to present remotely or ask for a refund.
3. How they read. Once when it arrives, probably on a phone. Again on the day, as a reference for directions and the parking code.
4. English, neutral with British usage as in the notes (car park, 24 h clock, day before month). "You" and "we".
5. Mode `redactar`. Source of truth is the notes.

## 2. Inventory of the notes
1. Venue changes from Hartley Hall (main campus) to the Marlowe Building, 2nd floor, room 2.14, north campus.
2. "25 min walk or bus 7 from the main gate, every 10 min". Two readings. (a) Walk and bus both from the main gate. (b) Only the bus from the main gate, walk measured from somewhere else. Which gate is not said.
3. Reason. Water damage in Hartley Hall after the storm on 3 March. Building closed until April.
4. Dates unchanged, 19 and 20 March.
5. Day 1 starts 9:30, not 9:00, because the registration desk has to move.
6. Poster session moves from day 1 afternoon to day 2 at 11:00, room 2.20, because the 2.14 foyer is too small.
7. Posters max A1 portrait now, not A0, because the boards are smaller.
8. Parking in north campus car park P4, free with code RAW26 at the barrier, code valid only those two days.
9. Marlowe has a step-free entrance on the east side only. Lift to the 2nd floor. Main entrance has stairs.
10. Lunch still included both days.
11. Dinner on the 19th still at the Old Mill, 19:30. Shuttle now leaves from the Marlowe east entrance at 19:00. Not said whether the time changed too.
12. Whoever cannot attend because of the change gets a full refund if they ask by 12 March. After that, 50 %.
13. Remote presentation possible for speakers only. They must tell us by 10 March. We send a link.
14. Questions to workshop@raw-example.org.

## Main point
The workshop keeps its dates but moves to the Marlowe Building on the north campus, and the first day starts at 9:30. Two requests have deadlines on 10 and 12 March.

## Outline
1. Subject line with the change and what stays.
2. What changed (venue, room, dates same, later start).
3. Why, in one sentence.
4. The two deadlines, complete, because they expire within days.
5. Getting there, parking, step-free access.
6. Poster session and poster size.
7. Lunch and dinner.
8. Questions and signature.

Checked the outline alone. The east entrance appears in step-free access before the shuttle uses it. Nothing needs something that comes later.

## 3. Reading as the reader
- First draft listed the two deadlines at the top and repeated them in two sections at the end. Cause D-05, the same thing twice. Fixed by putting the whole content of each in the top list and deleting the two sections.
- "Day 1" and "day 2" made the reader convert to dates. Cause L-07 and L-03. Written as 19 March and 20 March throughout.
- "because the registration desk has to move" hid who acts. Now "because we have to move the registration desk" (O-02).
- "The shuttle now leaves" did not say which shuttle. Now "the shuttle to the dinner".
- Trip that stays. "From the main gate" assumes the reader knows which gate, and the notes do not say where to get off the bus. Missing data, flagged in the delivery notes.
- Trip that stays. "Tell us" and "ask" give no channel. The notes give the address for questions only. Flagged.
- No headings as such, only one-line labels, because the reader comes back to find one item. No greeting, the signature was requested.

## 4. Fidelity
Mechanical check (`fidelidad.py`), final run.
- Cifras, only in the original, "1". It is "day 1", now written as 19 March. Justified.
- Direcciones, only in the revised, "workshop@raw-example.org." False positive. The address is the same and the script kept the full stop that ends the sentence.
- Negaciones. "can't" became "cannot". Same meaning.
- Condiciones. "if" five more times. Each is a condition the notes carry in note form (free with code, full refund if they ask by, after that, speakers only), plus "If you come by car", which only says who the parking paragraph is for. "at most" is "max".
- Obligación. "has to" became "have to" (we move the desk). "can" is "possible for speakers". "hall to" is a false positive on "Hartley Hall to".
- Cuantificadores. "most" is part of "at most".

Claim by claim. 1 same. 2 same, ambiguity kept with the notes' own structure. 3 same. 4 same. 5 same, day 1 written as 19 March. 6 same, days written as dates. 7 same. 8 same. 9 same. 10 same. 11 same, "now" still covers place and time. 12 same, "after that" written as "if you ask after 12 March". 13 same. 14 same.
Additions. The subject line. "If you come by car". "to the dinner" after shuttle. Nothing else.
