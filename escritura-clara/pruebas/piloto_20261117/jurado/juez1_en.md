# Text evaluation

You are going to evaluate pairs of texts. Each case has a reader, a source material (an original text or a set of notes) and two versions, A and B, written from that material for that reader. You do not know who wrote each one. Judge each case on its own. The order A and B means nothing and changes from case to case.

For each version, do this.

1. **Fidelity.** Compare the version with the source material, fact by fact. List every error: a changed fact, a fact from the material that is missing, an added fact that the material does not contain, or a changed relation (who does what, whether something is an obligation or a permission, a condition or exception, a cause, an order or a deadline, who is covered). Mark each error as serious if it would make the reader do or understand something different, and minor if not. A correct calculation made from facts in the material is not an error. An explanation added for that reader is not an error if it is correct. If there are no errors, the list is empty.
2. **Clarity**, 1 to 5. Whether that reader understands it in one reading, without going back.
3. **Concision**, 1 to 5. Whether there are no words or content that reader does not need. A shorter text is not better for being shorter.
4. **Fit to the reader**, 1 to 5. Whether it answers what that reader came for, in their vocabulary, and is enough for them to act.

Then say which of the two you prefer for that reader, A, B or tie ("empate"), with one sentence of reason.

Your answer is ONLY a JSON array, with no text before or after, one object per case, in exactly this shape.

[{"caso": "case id", "A": {"errores": [{"grave": true, "detalle": "…"}], "claridad": 4, "concision": 3, "adecuacion": 4}, "B": {"errores": [], "claridad": 3, "concision": 4, "adecuacion": 3}, "preferencia": "A", "motivo": "…"}]

## Case `en_legal`

**Reader.** the author of a small personal blog who wants to use a photo published under CC BY 4.0, slightly cropped, and needs to know exactly what credit to give and where to put it. Not a lawyer.

### Source material (original text)

```text

Section 3 -- License Conditions.

Your exercise of the Licensed Rights is expressly made subject to the
following conditions.

  a. Attribution.

       1. If You Share the Licensed Material (including in modified
          form), You must:

            a. retain the following if it is supplied by the Licensor
               with the Licensed Material:

                 i. identification of the creator(s) of the Licensed
                    Material and any others designated to receive
                    attribution, in any reasonable manner requested by
                    the Licensor (including by pseudonym if
                    designated);

                ii. a copyright notice;

               iii. a notice that refers to this Public License;

                iv. a notice that refers to the disclaimer of
                    warranties;

                 v. a URI or hyperlink to the Licensed Material to the
                    extent reasonably practicable;

            b. indicate if You modified the Licensed Material and
               retain an indication of any previous modifications; and

            c. indicate the Licensed Material is licensed under this
               Public License, and include the text of, or the URI or
               hyperlink to, this Public License.

       2. You may satisfy the conditions in Section 3(a)(1) in any
          reasonable manner based on the medium, means, and context in
          which You Share the Licensed Material. For example, it may be
          reasonable to satisfy the conditions by providing a URI or
          hyperlink to a resource that includes the required
          information.

       3. If requested by the Licensor, You must remove any of the
          information required by Section 3(a)(1)(A) to the extent
          reasonably practicable.

       4. If You Share Adapted Material You produce, the Adapter's
          License You apply must not prevent recipients of the Adapted
          Material from complying with this Public License.

```

### Version A

```text

How to credit a cropped CC BY 4.0 photo on your blog

Put a credit line like this one directly under the photo.

    Photo by Maria Silva, cropped. Licensed under CC BY 4.0.

Use the photographer's name in place of the example name. Link the word "Photo" to the page where you found the photo. Link "CC BY 4.0" to https://creativecommons.org/licenses/by/4.0/.

That line covers what section 3(a) of the licence asks of anyone who shares the photo, changed or not. The rest of this note explains each part, so you can adapt the line to your case.


What the credit must contain

Two things are always required.

1. A statement that you changed the photo. You cropped it, so say so. One word, "cropped", is enough. If the page where you found the photo says that someone had already modified it, keep that note too.

2. The licence. Say that the photo is licensed under CC BY 4.0, and either link to the licence or include its text. On a blog the link is the practical choice.

Five more things are required only if the photographer supplied them with the photo. If they did, you must keep them.

3. The name of the creator, written the way the photographer asks, as long as the request is reasonable. This may be a pseudonym. If the photographer names anyone else who should be credited, credit them too.

4. A copyright notice, for example a line that starts with the © sign.

5. A notice that refers to the licence.

6. A notice that refers to the disclaimer of warranties.

7. A link to the photo, as far as that is reasonably practicable. On a blog it is.

If the photo came without one of these, for example with no copyright notice, you have nothing to keep for that item.


Where to put it

The licence does not name a place. It says you may meet these conditions "in any reasonable manner based on the medium, means, and context" in which you share the photo. A caption directly under the photo is a safe choice on a blog, because the reader sees the credit together with the photo.

The licence gives one example of what may be reasonable, which is a link to a page that includes the required information. So if the photo's original page shows the copyright notice, the licence notice and the disclaimer notice, the link in your credit line may be enough, and you would not need to copy them into your post.


Two obligations that may come up later

If the photographer asks you to remove any of the information in items 3 to 7, such as their name, you must remove it as far as reasonably practicable.

If you put a licence of your own on your cropped version, that licence must not prevent the people who receive it from complying with CC BY 4.0.

```

### Version B

```text

How to credit a cropped CC BY 4.0 photo on your blog

If the page where you found the photo names the creator and the license and nothing more, a caption like this one directly under the photo is enough.

    Photo by Ana Pérez, cropped. Licensed under CC BY 4.0.

Put the creator's name in place of "Ana Pérez". Make "Photo" a link to the original photo and "CC BY 4.0" a link to https://creativecommons.org/licenses/by/4.0/.

If the page gives more, such as a copyright notice, your credit must keep that too.


What the credit must contain

The requirements come from section 3(a) of the license. They are conditions, so your permission to use the photo depends on meeting them.

Two things are required in every case.

1. Say that the photo is licensed under CC BY 4.0, and link to the license. You may include the full text of the license in place of the link.
2. Say that you modified the photo. The word "cropped" does this. If the photo came with a note about earlier changes made by someone else, keep that note.

Five more things are required only if the licensor supplied them with the photo. The licensor is the person or organization that offers the photo under the license, often the photographer. Look at the page where you found the photo and keep each of these that appears there.

- The name of the creator, and of anyone else the licensor designated to receive credit. Give the names in the way the licensor asked, as long as that way is reasonable. If the licensor designated a pseudonym, use the pseudonym.
- A copyright notice, for example "© 2024 Ana Pérez".
- A notice that refers to the CC BY 4.0 license.
- A notice that refers to the disclaimer of warranties. The disclaimer is the part of the license that says the photo comes with no guarantees.
- A web address or link to the original photo. You must keep it as far as that is reasonably practicable.


Where to put the credit

The license names no place. You may meet the requirements above in any reasonable manner, given the medium, the means and the context in which you share the photo. The license gives one example. A link to a page that contains the required information may be a reasonable way to provide it.

On a blog, a caption under the photo is the common choice. A credit line at the end of the post is another.


If the licensor asks you to remove something

The licensor can ask you to remove any of the five items that came with the photo, such as the creator's name. You must then remove it, as far as that is reasonably practicable.


If you put a license of your own on the cropped photo

Section 3 has one more rule. If you share "Adapted Material" that you produced, the license you apply to it must not prevent the people who receive it from complying with CC BY 4.0. Section 3 does not say whether a slightly cropped photo counts as Adapted Material. The license defines that term in its section 1.

```

## Case `en_technical`

**Reader.** a developer who uses git every day but has never used git bisect, and needs to find which of the last 200 commits broke a unit test.

### Source material (original text)

```text

DESCRIPTION
-----------
This command uses a binary search algorithm to find which commit in
your project's history introduced a bug. You use it by first telling
it a "bad" commit that is known to contain the bug, and a "good"
commit that is known to be before the bug was introduced. Then `git
bisect` picks a commit between those two endpoints and asks you
whether the selected commit is "good" or "bad". It continues narrowing
down the range until it finds the exact commit that introduced the
change.

In fact, `git bisect` can be used to find the commit that changed
*any* property of your project; e.g., the commit that fixed a bug, or
the commit that caused a benchmark's performance to improve. To
support this more general usage, the terms "old" and "new" can be used
in place of "good" and "bad", or you can choose your own terms. See
section "Alternate terms" below for more information.

Basic bisect commands: start, bad, good
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As an example, suppose you are trying to find the commit that broke a
feature that was known to work in version `v2.6.13-rc2` of your
project. You start a bisect session as follows:

------------------------------------------------
$ git bisect start
$ git bisect bad                 # Current version is bad
$ git bisect good v2.6.13-rc2    # v2.6.13-rc2 is known to be good
------------------------------------------------

Once you have specified at least one bad and one good commit, `git
bisect` selects a commit in the middle of that range of history,
checks it out, and outputs something similar to the following:

------------------------------------------------
Bisecting: 675 revisions left to test after this (roughly 10 steps)
------------------------------------------------

You should now compile the checked-out version and test it. If that
version works correctly, type

------------------------------------------------
$ git bisect good
------------------------------------------------

If that version is broken, type

------------------------------------------------
$ git bisect bad
------------------------------------------------

Then `git bisect` will respond with something like

------------------------------------------------
Bisecting: 337 revisions left to test after this (roughly 9 steps)
------------------------------------------------

Keep repeating the process: compile the tree, test it, and depending
on whether it is good or bad run `git bisect good` or `git bisect bad`
to ask for the next commit that needs testing.

Eventually there will be no more revisions left to inspect, and the
command will print out a description of the first bad commit. The
reference `refs/bisect/bad` will be left pointing at that commit.

Bisect reset
~~~~~~~~~~~~

After a bisect session, to clean up the bisection state and return to
the original HEAD, issue the following command:

------------------------------------------------
$ git bisect reset
------------------------------------------------

By default, this will return your tree to the commit that was checked
out before `git bisect start`.  (A new `git bisect start` will also do
that, as it cleans up the old bisection state.)

With an optional argument, you can return to a different commit
instead:

------------------------------------------------
$ git bisect reset <commit>
------------------------------------------------

For example, `git bisect reset bisect/bad` will check out the first
bad revision, while `git bisect reset HEAD` will leave you on the
current bisection commit and avoid switching commits at all.

```

### Version A

```text

Finding the commit that broke a test with git bisect

git bisect finds the commit that introduced a bug by binary search. You give it one commit where the test fails and one earlier commit where it passed. It checks out a commit in the middle of that range, you run the test and report the result, and it halves the range again. For 200 commits that takes seven or eight test runs.


1. Start the session and mark the two ends

    $ git bisect start
    $ git bisect bad                 # the commit you are on fails the test
    $ git bisect good HEAD~200       # the test passed at this commit

Replace HEAD~200 with any commit, tag or hash where you know the test passed. If you are not sure it passed there, check that commit out and run the test before you start.

As soon as it has one bad and one good commit, git bisect checks out a commit in the middle of the range and prints something like this.

    Bisecting: 99 revisions left to test after this (roughly 7 steps)


2. Test the commit it checked out

Build the project if it needs building, then run the unit test. Report the result.

    $ git bisect good                # the test passes here
    $ git bisect bad                 # the test fails here

git bisect checks out the next commit to test and prints a smaller count.

    Bisecting: 49 revisions left to test after this (roughly 6 steps)


3. Repeat step 2 until it names the commit

Keep testing and answering good or bad. When no revisions are left to inspect, git bisect prints a description of the first bad commit. That is the commit that broke the test. The reference refs/bisect/bad is left pointing at it.


4. End the session

    $ git bisect reset

This cleans up the bisect state and returns you to the commit you had checked out before git bisect start. Until you run it, your working tree stays on the last commit git bisect checked out.

You can return to a different commit by passing it as an argument.

    $ git bisect reset bisect/bad    # check out the first bad commit
    $ git bisect reset HEAD          # stay on the commit checked out now

Running git bisect start again also cleans up the old session.

```

### Version B

```text

Find the commit that broke a test with git bisect

`git bisect` finds the commit in about 8 test runs. It is a binary search over the history. You mark the current commit as bad and the commit from 200 back as good. Git checks out a commit in the middle, you run the test there and report the result, and each answer halves the range that can still contain the commit you are looking for.


1. Start a session

Run these commands on the branch where the test fails.

    $ git bisect start
    $ git bisect bad                # the commit you are on fails the test
    $ git bisect good HEAD~200      # the test passed 200 commits back

`HEAD~200` is the commit 200 commits before the current one. You can put any tag or commit hash in its place. It must be a commit where you know the test passed, from before the test broke.

Once git has at least one bad and one good commit, it checks out a commit in the middle of that range and prints something like this.

    Bisecting: 99 revisions left to test after this (roughly 7 steps)
    [c62cc9fda828c852d04d80dd60c934b236f5e97b] Subject line of the commit


2. Test the commit and report the result

Build the checked-out version if your project needs it, and run the unit test. Then run one of these two commands.

    $ git bisect good     # the test passes
    $ git bisect bad      # the test fails

Git checks out the next commit to test and prints a new count.

    Bisecting: 49 revisions left to test after this (roughly 6 steps)

Repeat this step until git has no revisions left to test.


3. Read the answer

When no revisions are left, git prints a description of the first bad commit. That is the commit that broke the test.

    5d4e3c731c4713abbd3a0cd64ed4a37d725d3c92 is the first bad commit
    commit 5d4e3c731c4713abbd3a0cd64ed4a37d725d3c92
    Author: ...

The reference `refs/bisect/bad` now points at that commit, so `git show refs/bisect/bad` displays its changes.


4. End the session

    $ git bisect reset

This cleans up the bisection state and returns you to the commit that was checked out before `git bisect start`. A new `git bisect start` does the same, because it cleans up the old bisection state.

To return to a different commit, pass it as an argument, as in `git bisect reset <commit>`. Here are two examples.

    $ git bisect reset bisect/bad   # check out the first bad commit
    $ git bisect reset HEAD         # stay on the commit git checked out last


What these steps leave out

- A commit that cannot be tested at all, for example because it does not build. The manual covers that case under `git bisect skip`.
- `git bisect run <command>`, also in the manual. It runs your test command at each commit and reports the result for you.
- Other searches. `git bisect` can find the commit that changed any property of the project, such as the commit that fixed a bug or the one that improved a benchmark. For those you can use the terms "old" and "new" in place of "good" and "bad", or choose your own. See the section "Alternate terms" of the manual.

```

## Case `en_admin`

**Reader.** a traveller who booked a flight with a U.S. airline. The airline later gave the flight a new number and rebooked them on it, with the same departure time. They want to know whether they can still get a refund as if the flight had been cancelled.

### Source material (original text)

```text

Airline Refunds and Other Consumer Protections

SUMMARY: The U.S. Department of Transportation (Department or DOT) is extending its current enforcement discretion, announced on December 5, 2025, regarding specific refund regulations. Under current regulations, a flight assigned a different flight number than was active at the time of ticket purchase is considered a "cancelled flight," making the consumer eligible for a prompt refund and related notifications. The Department is extending its discretion to not enforce these requirements for renumbered flights, provided that the passenger is rebooked on a flight with a new number and the flight operates without any "significant change or delay" as defined in its regulations. This extension provides the Department with the necessary time to complete the pending rulemaking addressing the definition of a flight cancellation.

```

### Version A

```text

Can you get a refund because your flight got a new number?

On paper yes, but you cannot count on it. The refund rule still covers your flight. The U.S. Department of Transportation (DOT) has decided not to enforce that rule in a case like yours, as long as the flight operates without a significant change or delay.

Under current DOT regulations, a flight that is given a different number from the one it had when you bought your ticket counts as a "cancelled flight". That makes you eligible for a prompt refund and for the related notifications.

The DOT has not changed those regulations. On December 5, 2025 it announced that it would not enforce the refund and notification requirements for renumbered flights, and it has now extended that decision ("Airline Refunds and Other Consumer Protections", Federal Register document 2026-13675). The decision applies when two conditions are met.

1. The airline rebooked you on a flight with a new number. This is your case.
2. The flight operates without any "significant change or delay", as the DOT's regulations define that term.

When both are met, an airline that does not refund you faces no action from the DOT. You can still ask the airline for the refund, because the regulations still make you eligible.

The second condition is the open one. The same departure time does not settle it, for two reasons. First, the condition looks at how the flight actually operates, so a significant delay on the day of travel would count. Second, the summary of the DOT document does not give the definition of "significant change or delay", so it does not say which other changes to your flight would count. The definition is in the DOT's refund regulations, in title 14 of the Code of Federal Regulations, part 260. If your flight has a significant change or delay under that definition, the DOT's decision not to enforce does not cover it.

The summary gives no end date for the extension. The DOT says the extension gives it the time it needs to finish a pending rule on what counts as a flight cancellation, so the answer may change when that rule is finished.

```

### Version B

```text

Can you get a refund when the airline only changed your flight number?

Probably not, as long as the renumbered flight runs without a significant change or delay. The regulation that treats your flight as cancelled is still in force, but the U.S. Department of Transportation (DOT) has decided not to enforce it in a situation like yours. An airline that refuses the refund in that situation will not face action from DOT.


What the regulation says

Under current DOT regulations, a flight that is given a different flight number from the one it had when you bought your ticket counts as a "cancelled flight". A cancelled flight makes you eligible for a prompt refund and for related notifications.


What DOT has decided

On December 5, 2025, DOT announced that it would use its discretion not to enforce those requirements for renumbered flights. This notice extends that decision. The decision covers a renumbered flight only when both of these are true.

1. The airline rebooked you on the flight with the new number.
2. That flight operates without a "significant change or delay", as DOT's regulations define that term.


What this means for you

You meet the first condition. An unchanged departure time points toward the second, but it does not settle it. The summary of the notice does not spell out what counts as a significant change or delay. The definition is in DOT's refund regulations, and a flight can change in other ways than its departure time. The condition also depends on how the flight actually operates, which you will only know on the day.

If your flight does end up with a significant change or delay, DOT's decision not to enforce no longer covers the airline.

You can still ask the airline for the refund. The notice limits what DOT will enforce. It does not tell airlines to refuse.


How long this lasts

The decision is temporary. DOT extended it to have time to finish a pending rulemaking on the definition of a flight cancellation. The summary gives no end date and does not say what the new definition will be.

```

## Case `en_email`

**Reader.** the 140 members of a running club, from beginners to experienced runners, who may enter the club's first 10 km race.

### Source material (notes)

```text

Notes for an email to club members about the club's first 10 km race
- Sunday 14 December, start 9:00 at the main gate of Victoria Park. 10 km, two laps of the park
- entry £12 for members, £18 for non-members (friends welcome). entries close Sunday 7 December at midnight, or earlier if we reach 300 runners
- enter on the club website. members use the code CLUB10 to get the member price
- bib pick-up Saturday 13 December 2 to 5pm at the clubhouse, or on race day 7:45 to 8:30 at the start. no pick-up after 8:30
- the course closes at 10:30. anyone still running then is asked to stop
- we need 25 volunteer marshals, 8:15 to 10:45. volunteers get a free entry to the January 5 km. sign up with Tom at training
- Park Road is closed 8:00 to 11:00. park at the leisure centre car park, free on Sundays
- no refunds unless the race is cancelled. entries can be transferred to another runner until 10 December
- from Dana Okafor, race director

```

### Version A

```text

Subject: Enter the club's first 10 km race on Sunday 14 December

Dear members,

The club is holding its first 10 km race on Sunday 14 December, and I hope you will either run it or help us put it on. The race starts at 9:00am at the main gate of Victoria Park and is two laps of the park.

How to enter
Enter on the club website. Entry costs £12 for members and £18 for non-members, and friends are welcome. Type the code CLUB10 when you enter to get the member price.

Entries close at midnight on Sunday 7 December. They will close sooner if we reach 300 runners, so enter early to be sure of a place.

We cannot refund an entry unless the race is cancelled. If you find you cannot run, you can transfer your entry to another runner until 10 December.

Time limit
The course closes at 10:30am, an hour and a half after the start, and anyone still running then will be asked to stop. To finish in time you need to average 9 minutes per kilometre or faster.

Collecting your bib (your race number)
Collect it at one of these two times.
- Saturday 13 December, 2:00pm to 5:00pm, at the clubhouse
- Race day, 7:45am to 8:30am, at the start

We cannot hand out bibs after 8:30am on race day.

Getting there
Park Road will be closed from 8:00am to 11:00am. Park at the leisure centre car park, which is free on Sundays.

If you would rather help than run
We need 25 volunteer marshals from 8:15am to 10:45am. Every volunteer gets a free entry to the club's 5 km race in January. To sign up, speak to Tom at training.

Dana Okafor
Race director

```

### Version B

```text

Subject: Club 10 km race on Sunday 14 December, enter by 7 December

Hi everyone,

The club's first 10 km race is on Sunday 14 December. It starts at 9:00am at the main gate of Victoria Park and covers two laps of the park. To run, enter on the club website by midnight on Sunday 7 December. Entries close sooner if we reach 300 runners.

Time limit

The course closes at 10:30am, an hour and a half after the start. To finish in time you need to average 9 minutes per kilometre or faster, which is about 14 and a half minutes per mile. We will ask anyone still running at 10:30am to stop.

Price and entry

Entry costs £12 for members and £18 for non-members, and friends are welcome. If you are a member, use the code CLUB10 when you enter to get the member price.

We give refunds only if the race is cancelled. If you enter and then cannot run, you can transfer your entry to another runner until Wednesday 10 December.

Race number

Collect your race number, also called your bib, at one of these two times.

- Saturday 13 December, from 2pm to 5pm, at the clubhouse
- Race day, from 7:45am to 8:30am, at the start

We cannot give out race numbers after 8:30am.

Parking

Park Road is closed from 8:00am to 11:00am on race day. Park at the leisure centre car park, which is free on Sundays.

Volunteering

We need 25 volunteer marshals from 8:15am to 10:45am. The shift covers the whole race, so it is for people who are not running. Each volunteer gets a free entry to the January 5 km. To sign up, speak to Tom at training.

Dana Okafor
Race director

```

## Case `en_report`

**Reader.** the community services committee of a small town council, which must decide whether to open the public library on Sunday afternoons. Not librarians.

### Source material (notes)

```text

Notes for a report to the committee on Sunday opening at the library
- the library opens Monday to Saturday. in the last survey 250 of 412 responses (61%) asked for Sunday opening, most for 1pm to 5pm
- proposal: open Sundays 1pm to 5pm for a one-year trial. 48 Sundays a year (closed on 4 holiday Sundays)
- each Sunday needs 2 staff for 4 hours, at the Sunday rate of £19.50 an hour (weekday rate £15)
- heating and lighting about £35 per Sunday
- self-service issue and return machines work without staff. no security guard needed, the building is alarmed
- a similar town, Ashby, ran the same trial and had 90 to 140 visits per Sunday, mostly families and students. our weekday average is 210 visits
- this year's budget line for service improvements has £12,000 unspent
- the head librarian recommends a 6-month trial first, then a decision on the rest of the year

```

### Version A

```text

Opening the library on Sunday afternoons
Report to the Community Services Committee

1. The decision

The committee is asked to decide whether the library should open on Sundays from 1pm to 5pm as a trial. If the answer is yes, there are two ways to run it.

Option A. A one-year trial, as proposed. The library would open on 48 Sundays at a cost of £9,168.

Option B. A six-month trial, followed by a decision on the rest of the year. The head librarian recommends this option. The library would open on about 24 Sundays at a cost of about £4,600.

This year's budget for service improvements has £12,000 unspent, which is enough for either option.

2. Why Sunday opening is being considered

The library opens from Monday to Saturday. In the last survey, 250 of the 412 responses (61%) asked for Sunday opening, and most of those asked for 1pm to 5pm.

3. What it would cost

Each Sunday would cost about £191.

  Staff, 2 people for 4 hours at £19.50 an hour      £156
  Heating and lighting                               about £35
  Total per Sunday                                   about £191

Staff are paid £19.50 an hour on Sundays, compared with £15 on weekdays. No security guard is included, because the building is alarmed. Visitors would borrow and return books at the self-service machines, which work without staff.

The library would stay closed on the 4 Sundays that fall on holidays, so a full year means 48 Sundays.

  Option A, 48 Sundays       £9,168      leaves £2,832 of the £12,000
  Option B, about 24 Sundays about £4,600  leaves about £7,400 of the £12,000

The exact figure for Option B depends on how many of the 4 holiday Sundays fall within the six months.

One point needs checking before a start date is set. The £12,000 belongs to this year's budget. A one-year trial will run past the end of the budget year, and a six-month trial may do so too, depending on when it starts. The committee should confirm that the money can be carried forward.

4. How many people might come

We have no Sunday figures of our own. The best guide is Ashby, a similar town that ran the same trial. Ashby had between 90 and 140 visits each Sunday, mostly from families and students. For comparison, our library averages 210 visits on a weekday.

If our Sundays matched Ashby's, each visit would cost the council between about £1.40 and £2.10.

5. Comparing the two options

Option A commits £9,168 now and gives a full year of visit figures, covering every season, before the committee looks at the question again.

Option B commits about half that sum. After six months the committee would have the library's own visit figures and could decide on the second half of the year using them, with about £7,400 still unspent. If the committee then chose to continue, the total cost over the year would be the same as Option A.

```

### Version B

```text

Sunday afternoon opening at the library
Report to the Community Services Committee

The library now opens from Monday to Saturday. The proposal is to open it on Sundays too, from 1pm to 5pm, for a one-year trial. The trial would cost an estimated £9,168. This year's budget line for service improvements has £12,000 unspent, which is more than the trial would cost. The head librarian recommends a six-month trial first, followed by a decision on the rest of the year.

The options

Option                   Sundays open   Cost at £191 a Sunday   Left of the £12,000
One-year trial           48             £9,168                  £2,832
Six-month trial first    24             £4,584                  £7,416

The one-year trial is the proposal. Its 48 Sundays leave out 4 holiday Sundays, when the library would stay closed.

The six-month trial is the head librarian's recommendation. Its figures assume that half of the 48 Sundays fall in those six months. If the committee then continued for the rest of the year, the total would be the same £9,168.

The six-month trial commits half the money. It would also let the committee take its second decision with the library's own Sunday visit numbers. Today the only numbers come from another town.

The third option is to keep the present opening days, at no cost.

Where the £191 a Sunday comes from

Staff, 2 people for 4 hours at £19.50 an hour    £156
Heating and lighting, about                       £35
Total for one Sunday                             £191

The £19.50 is the Sunday pay rate. The weekday rate is £15.

No security guard is needed, because the building is alarmed. The self-service machines for borrowing and returning books work without staff.

What residents asked for

In the last survey, 250 of 412 responses (61%) asked for Sunday opening. Most of them asked for 1pm to 5pm, the hours proposed.

How many visits to expect

The library has no Sunday visit numbers of its own. Ashby, a similar town, ran the same trial and had from 90 to 140 visits per Sunday, mostly from families and students. The library here averages 210 visits on a weekday.

If Sundays here drew the same numbers as Ashby's, each visit would cost from £1.36 to £2.12. That is £191 divided by 140 visits and by 90 visits.

What this report does not cover

The information behind this report leaves three questions open.

- When the trial would start. The £12,000 is in this year's budget. If part of the trial fell in the next budget year, the committee would need to confirm how that part is paid for.
- Whether Ashby kept Sunday opening after its trial.
- Why the head librarian recommends six months first.

```

## Case `en_instructions`

**Reader.** new members of a community garden who have just been given their first plot.

### Source material (notes)

```text

Notes for instructions for new members of the community garden
- each plot is 3 m by 5 m. plot numbers are on the map on the shed door
- shed code 4719. it changes every 3 months, by email. lock the shed every time you leave, even if other people are in the garden
- watering: hoses from the two taps only before 9am or after 6pm, May to September (water company rule). watering cans any time. the taps are off November to March because of frost, so use the rainwater butts then
- grow anything except trees and invasive plants. mint only in pots. no bamboo
- no chemical pesticides or weedkillers. slug pellets only of the organic iron phosphate kind
- compost: green waste in the left-hand bays. no cooked food. diseased plants go in a bag and you take them home
- from April to October at least two thirds of your plot must be cultivated. if a plot looks neglected for 6 weeks the committee writes to you, and if nothing changes in the next 4 weeks the plot goes to the next person on the waiting list
- work days are the first Saturday of each month, 10 to 12. come to at least 3 a year
- annual fee £30, due 1 April. plots given out after 1 October pay half for that year
- questions to Ruth, the plots secretary, on the garden WhatsApp group or at work days

```

### Version A

```text

Your new plot: what you need to know

Welcome to the garden. These are the rules and routines every plot holder follows. If anything is unclear, ask Ruth, the plots secretary, on the garden WhatsApp group or at a work day.

Finding your plot
Each plot is 3 m by 5 m. The map on the shed door shows where each plot number is.

The shed
1. Open the shed with the code 4719.
2. Lock the shed every time you leave, even if other people are still in the garden.

The code changes every 3 months. You will get the new one by email.

Watering
You can use a watering can at any time of day, all year. Hoses and taps depend on the month.

- May to September. Use a hose from the two taps only before 9am or after 6pm. This is a water company rule.
- April and October. The taps are on and there is no time limit on hoses.
- November to March. The taps are turned off because of frost. Fill your watering can from the rainwater butts.

What you can grow
Grow anything you like, with these exceptions.
- No trees.
- No bamboo or other invasive plants.
- Mint only in pots, never in the ground.

Pests and weeds
Do not use chemical pesticides or weedkillers. The only slug pellets allowed are the organic kind made with iron phosphate, so check the packet before you buy.

Compost
- Put green waste in the left-hand compost bays.
- Do not put cooked food in the compost.
- Put diseased plants in a bag and take them home. They must not go in the compost.

Keeping your plot in use
From April to October, at least two thirds of your plot must be cultivated. On a 15 square metre plot, that is 10 square metres.

If a plot looks neglected for 6 weeks, the committee writes to the plot holder. If nothing changes in the 4 weeks after that, the plot goes to the next person on the waiting list.

Work days
Work days are on the first Saturday of each month, from 10am to 12 noon. Come to at least 3 a year.

Annual fee
The fee is £30 a year, due on 1 April. If you were given your plot after 1 October, you pay half, £15, for that year.

```

### Version B

```text

Getting started on your plot

This sheet covers what you need on your first visits and the garden's rules. Three sections say what the garden asks of you each year. Keep your plot cultivated, come to work days and pay the annual fee.

Find your plot

Each plot is 3 m by 5 m. The map on the shed door shows every plot with its number.

Open and lock the shed

The shed code is 4719. The code changes every 3 months, and the new one comes by email.

Lock the shed every time you leave, even if other people are still in the garden.

Water your plot

You can water with a watering can at any time.

Hoses run from the two taps. From May to September you can use a hose only before 9am or after 6pm. This is a water company rule, and it names only those months. For April and October, ask Ruth, the plots secretary, whether the same hours apply.

From November to March the taps are turned off because of frost. In those months, fill your watering can from the rainwater butts, the containers that collect rainwater.

Choose what to grow

You can grow anything except trees and invasive plants. Invasive plants are ones that spread quickly and are hard to remove. Bamboo is not allowed, and mint is allowed only in pots.

Control pests and weeds without chemicals

You must not use chemical pesticides or weedkillers. The only slug pellets allowed are the organic kind made with iron phosphate. Check the pack, which may call it ferric phosphate.

Compost your waste

Put green waste, meaning plant material from your plot, in the left-hand compost bays. Do not put cooked food in them. Put diseased plants in a bag and take them home.

Keep your plot cultivated

From April to October, at least two thirds of your plot must be cultivated. That is 10 of its 15 square metres.

If your plot looks neglected for 6 weeks, the committee writes to you. If nothing changes in the 4 weeks after that, your plot goes to the next person on the waiting list.

Come to work days

Work days are on the first Saturday of each month, from 10am to 12 noon. On a work day, members look after the garden together. Come to at least 3 a year.

Pay the annual fee

The annual fee is £30 and is due on 1 April. If you were given your plot after 1 October, you pay half, £15, for that year.

Ask Ruth

Take your questions to Ruth on the garden WhatsApp group or at a work day.

```
