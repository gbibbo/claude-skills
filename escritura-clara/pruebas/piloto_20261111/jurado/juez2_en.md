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

**Reader.** a software developer who distributes a program under the GPL version 3 and wants to know which terms they may add to their own code and what happens to terms they may not add. Not a lawyer.

### Source material (original text)

```text

7. Additional Terms.

"Additional permissions" are terms that supplement the terms of this
License by making exceptions from one or more of its conditions.
Additional permissions that are applicable to the entire Program shall
be treated as though they were included in this License, to the extent
that they are valid under applicable law.  If additional permissions
apply only to part of the Program, that part may be used separately
under those permissions, but the entire Program remains governed by
this License without regard to the additional permissions.

When you convey a copy of a covered work, you may at your option
remove any additional permissions from that copy, or from any part of
it.  (Additional permissions may be written to require their own
removal in certain cases when you modify the work.)  You may place
additional permissions on material, added by you to a covered work,
for which you have or can give appropriate copyright permission.

Notwithstanding any other provision of this License, for material you
add to a covered work, you may (if authorized by the copyright holders of
that material) supplement the terms of this License with terms:

a) Disclaiming warranty or limiting liability differently from the
    terms of sections 15 and 16 of this License; or

b) Requiring preservation of specified reasonable legal notices or
    author attributions in that material or in the Appropriate Legal
    Notices displayed by works containing it; or

c) Prohibiting misrepresentation of the origin of that material, or
    requiring that modified versions of such material be marked in
    reasonable ways as different from the original version; or

d) Limiting the use for publicity purposes of names of licensors or
    authors of the material; or

e) Declining to grant rights under trademark law for use of some
    trade names, trademarks, or service marks; or

f) Requiring indemnification of licensors and authors of that
    material by anyone who conveys the material (or modified versions of
    it) with contractual assumptions of liability to the recipient, for
    any liability that these contractual assumptions directly impose on
    those licensors and authors.

```

### Version A

```text

7. Additional Terms

This part of the License covers the terms you may add to material that you add to a covered work. There are two groups, each with its own condition: additional permissions, and six other kinds of terms.

Two words here have the meaning this License gives them. To convey a work is to pass it on so that other people can make or receive copies. A covered work is the Program or a work based on the Program.


Additional permissions

"Additional permissions" are terms that supplement the terms of this License by making exceptions from one or more of its conditions.

You may place additional permissions on material that you add to a covered work, if you have or can give appropriate copyright permission for that material.

The effect of additional permissions depends on whether they apply to the entire Program or only to part of it.

- Additional permissions that apply to the entire Program are treated as though they were included in this License, to the extent that they are valid under applicable law.
- If additional permissions apply only to part of the Program, that part may be used separately under those permissions. But the entire Program remains governed by this License, without regard to the additional permissions.

When you convey a copy of a covered work, you may remove any additional permissions from that copy, or from any part of it, if you choose. Additional permissions may also be written to require their own removal in certain cases when you modify the work.


Six other kinds of terms

For material you add to a covered work, you may supplement the terms of this License with terms of the six kinds listed below, if the copyright holders of that material authorize you to. This applies despite any other provision of this License.

A term of this kind may:

a) disclaim warranty or limit liability differently from the terms of sections 15 and 16 of this License, or

b) require that specified reasonable legal notices or author attributions be preserved in that material or in the Appropriate Legal Notices displayed by works containing it, or

c) prohibit misrepresentation of the origin of that material, or require that modified versions of that material be marked in reasonable ways as different from the original version, or

d) limit the use for publicity purposes of names of licensors or authors of the material, or

e) decline to grant rights under trademark law for use of some trade names, trademarks, or service marks, or

f) require indemnification of the licensors and authors of that material, which means compensating them. The term may require it from anyone who conveys the material (or modified versions of it) with contractual assumptions of liability to the recipient, that is, anyone who conveys it and takes on liability to the recipient by contract. The indemnification covers any liability that these contractual assumptions directly impose on those licensors and authors.

This passage does not say what happens to terms that are neither additional permissions nor one of these six kinds.

```

### Version B

```text

7. Additional Terms.

This part of section 7 says which terms you may attach to material you add to a covered work. There are two kinds. Additional permissions relax the License. Six other kinds of terms, listed at the end, supplement it. The passage does not say what happens to a term that fits neither kind.

"Convey", "covered work", "the Program" and "Appropriate Legal Notices" are defined elsewhere in the License and keep those meanings here.


Additional permissions

An additional permission is a term that supplements the License by making an exception to one or more of its conditions.

You may place additional permissions on material that you add to a covered work, as long as you have, or can give, appropriate copyright permission for that material.

The effect of an additional permission depends on how much of the Program it covers.

- If it applies to the entire Program, it is treated as though it were included in the License, to the extent that it is valid under applicable law.

- If it applies only to part of the Program, that part may be used separately under the permission. The entire Program remains governed by the License, without regard to the additional permission.

Additional permissions can be removed. When you convey a copy of a covered work, you may choose to remove any additional permissions from that copy, or from any part of it. An additional permission may also be written so that it requires its own removal in certain cases when you modify the work.


Other terms you may add

For material that you add to a covered work, you may supplement the License with terms of the kinds listed below, if the copyright holders of that material authorize you to do so. You may do this even where another provision of the License would say otherwise.

The terms may do any of the following.

a) Disclaim warranty or limit liability in a different way from sections 15 and 16 of the License.

b) Require that specified reasonable legal notices or author attributions be preserved, either in that material or in the Appropriate Legal Notices displayed by works that contain it.

c) Prohibit misrepresenting the origin of that material, or require that modified versions of it be marked in reasonable ways as different from the original version.

d) Limit the use of the names of the material's licensors or authors for publicity purposes.

e) Decline to grant rights under trademark law for the use of some trade names, trademarks or service marks.

f) Require indemnification of the material's licensors and authors. The duty to indemnify, that is, to compensate them, falls on anyone who conveys the material, or a modified version of it, and in doing so assumes liability to the recipient by contract. It covers any liability that those contractual assumptions directly impose on the licensors and authors.

```

## Case `en_technical`

**Reader.** a developer who uses git every day (commit, branch, merge, plain rebase) but has never used the --onto or --fork-point options.

### Source material (original text)

```text

--onto <newbase>::
	Starting point at which to create the new commits. If the
	`--onto` option is not specified, the starting point is
	`<upstream>`.  May be any valid commit, and not just an
	existing branch name.
+
As a special case, you may use "A\...B" as a shortcut for the
merge base of A and B if there is exactly one merge base. You can
leave out at most one of A and B, in which case it defaults to HEAD.

See TRANSPLANTING A TOPIC BRANCH WITH --ONTO above for examples.


--fork-point::
--no-fork-point::
	Use reflog to find a better common ancestor between `<upstream>`
	and `<branch>` when calculating which commits have been
	introduced by `<branch>`.
+
When `--fork-point` is active, 'fork_point' will be used instead of
`<upstream>` to calculate the set of commits to rebase, where
'fork_point' is the result of `git merge-base --fork-point <upstream>
<branch>` command (see linkgit:git-merge-base[1]).  If 'fork_point'
ends up being empty, the `<upstream>` will be used as a fallback.
+
If `<upstream>` or `--keep-base` is given on the command line, then
the default is `--no-fork-point`, otherwise the default is
`--fork-point`. See also `rebase.forkpoint` in linkgit:git-config[1].
+
If your branch was based on `<upstream>` but `<upstream>` was rewound and
your branch contains commits which were dropped, this option can be used
with `--keep-base` in order to drop those commits from your branch.
+
See also INCOMPATIBLE OPTIONS below.

```

### Version A

```text

git rebase: the --onto and --fork-point options

`--onto` sets where rebase creates the new commits. `--fork-point` changes how rebase calculates which commits to rebase.

In this text, `<upstream>` is the branch you name in a plain `git rebase <upstream>`, and `<branch>` is the branch being rebased.


--onto <newbase>

`<newbase>` is the starting point at which rebase creates the new commits. If you do not specify `--onto`, the starting point is `<upstream>`.

`<newbase>` may be any valid commit. It does not have to be the name of an existing branch.

As a special case, you may write `A...B` as a shortcut for the merge base of A and B, which is their best common ancestor. You may do this if there is exactly one merge base. You can leave out at most one of A and B, and the one you leave out defaults to HEAD.

For examples, see the section TRANSPLANTING A TOPIC BRANCH WITH --ONTO, earlier in the git-rebase manual page.


--fork-point and --no-fork-point

`--fork-point` makes rebase use the reflog to find a better common ancestor between `<upstream>` and `<branch>`. The reflog is git's local record of the commits a branch has pointed to. Rebase uses that ancestor when it calculates which commits `<branch>` has introduced.

The ancestor is called fork_point. When `--fork-point` is active, rebase uses fork_point instead of `<upstream>` to calculate the set of commits to rebase. fork_point is the result of this command (see git-merge-base(1)):

    git merge-base --fork-point <upstream> <branch>

If fork_point ends up empty, rebase falls back to `<upstream>`.

Which of the two is the default depends on the command line. If you give `<upstream>` or `--keep-base`, the default is `--no-fork-point`. Otherwise, the default is `--fork-point`. See also `rebase.forkpoint` in git-config(1).

Here is a case where `--fork-point` helps. Suppose your branch was based on `<upstream>`, then `<upstream>` was rewound, and your branch contains commits that the rewind dropped. You can use `--fork-point` together with `--keep-base` to drop those commits from your branch.

See also the section INCOMPATIBLE OPTIONS, later in the git-rebase manual page.

```

### Version B

```text

git rebase: the --onto and --fork-point options

A plain `git rebase <upstream>` decides two things for you. It decides which commits to replay, which are the ones your branch has and `<upstream>` does not. It also decides where to recreate them, which is on top of `<upstream>`. `--onto` changes where the commits go. `--fork-point` changes how git works out which commits to replay.

In what follows, `<branch>` is the branch being rebased.


--onto <newbase>

`<newbase>` is the starting point at which the new commits are created. If you do not give `--onto`, the starting point is `<upstream>`.

`<newbase>` may be any valid commit. It does not have to be the name of an existing branch.

For example, `git rebase --onto main topicA topicB` takes the commits that topicB has and topicA does not, and recreates them on top of main.

There is one special case. You may write `A...B` as a shortcut for the merge base of A and B, which is their common ancestor. This works only if A and B have exactly one merge base. You can leave out at most one of A and B, and the one you leave out defaults to HEAD. So `--onto main...` means the merge base of main and HEAD.

For examples, see the section TRANSPLANTING A TOPIC BRANCH WITH --ONTO earlier in this manual page.


--fork-point
--no-fork-point

To work out which commits `<branch>` has introduced, git needs a common ancestor of `<upstream>` and `<branch>`. With `--fork-point`, git uses the reflog to find a better common ancestor. The reflog is git's local record of where a branch has pointed in the past.

When `--fork-point` is active, git computes a commit called fork_point and uses it instead of `<upstream>` to calculate the set of commits to rebase. fork_point is the result of this command (see git-merge-base(1)).

    git merge-base --fork-point <upstream> <branch>

If fork_point turns out to be empty, git falls back to `<upstream>`.

The default depends on what you type.

- If you give `<upstream>` or `--keep-base` on the command line, the default is `--no-fork-point`.
- Otherwise the default is `--fork-point`.

See also `rebase.forkpoint` in git-config(1).

The option helps in this situation. Your branch was based on `<upstream>`. Then `<upstream>` was rewound, meaning it was moved back and lost commits it used to contain. Your branch still contains those dropped commits. Use `--fork-point` together with `--keep-base` to drop them from your branch.

See also INCOMPATIBLE OPTIONS later in this manual page.

```

## Case `en_admin`

**Reader.** the benefits manager of a small company that offers a group health plan, who needs to know what these rules change and whether they affect the company. Not a lawyer.

### Source material (original text)

```text

Transparency in Coverage

These final rules set forth requirements that amend the regulations under the Public Health Service Act, the Employee Retirement Income Security Act of 1974, and the Internal Revenue Code regarding price transparency reporting requirements for non- grandfathered group health plans and health insurance issuers offering non-grandfathered group and individual health insurance coverage. Specifically, these final rules are intended to improve the standardization, accuracy, and accessibility of public pricing disclosures in line with the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information." With respect to the In- network Rate and out-of-network Allowed Amount machine-readable files, these final rules aim to achieve these goals by adding new contextual files and additional data elements like product type, provider network name, and provider network identifier; changing the reporting level for aggregation of data; removing in-network rates for unlikely provider- to-service mappings; increasing the reporting period and lowering the claims threshold for out-of-network historical data; and reducing the reporting cadence. These final rules also aim to improve the findability of all publicly disclosed machine-readable files required under the Transparency in Coverage rules, including the prescription drug file, by requiring a text file containing contact information for the files, and a footer with website URLs. These final rules also require pricing information that is made available through an online consumer tool and on paper (upon request), to also be made available by phone, and establish that the satisfaction of such requirement also satisfies the requirements of section 114 of the No Surprises Act (including for grandfathered group health plans and health insurance issuers offering grandfathered group and individual health insurance coverage that are not otherwise subject to these final rules).

```

### Version A

```text

Transparency in Coverage: what the final rules change

These final rules change the price transparency reporting requirements for non-grandfathered group health plans and for health insurers offering non-grandfathered coverage. They are intended to improve the standardization, accuracy, and accessibility of public pricing disclosures.


Does this affect your company?

It depends on whether your company's group health plan is grandfathered. Broadly, a grandfathered plan is one that already existed when the Affordable Care Act became law and has kept that status since.

- If the plan is non-grandfathered, the requirements in these final rules apply to it.
- If the plan is grandfathered, it comes up in one place only, at the end of the part on pricing information by phone.

The requirements also apply to insurers that offer non-grandfathered group and individual health insurance coverage. The final rules call them health insurance issuers.


What changes

The Transparency in Coverage rules require certain machine-readable files to be disclosed publicly. These are data files formatted for software to read. The final rules change two of those files, make all of them easier to find, and add pricing information by phone.

Changes to the In-network Rate and out-of-network Allowed Amount files

For these two machine-readable files, the final rules aim to improve standardization, accuracy, and accessibility by:

- adding new contextual files and additional data elements like product type, provider network name, and provider network identifier
- changing the reporting level for aggregation of data
- removing in-network rates for unlikely provider-to-service mappings, that is, unlikely pairings of a provider with a service
- increasing the reporting period and lowering the claims threshold for out-of-network historical data
- reducing the reporting cadence, so that reporting is less frequent

All the files become easier to find

The final rules also aim to improve the findability of all the publicly disclosed machine-readable files that the Transparency in Coverage rules require, including the prescription drug file. To do that, the final rules require:

- a text file containing contact information for the files, and
- a footer with website URLs

Pricing information by phone

Pricing information is made available through an online consumer tool and, upon request, on paper. The final rules require it to be made available by phone as well.

The final rules establish that meeting this phone requirement also satisfies the requirements of section 114 of the No Surprises Act. This holds as well for grandfathered group health plans, and for insurers offering grandfathered group and individual health insurance coverage, that are not otherwise subject to these final rules.


Where the final rules sit in the law

The final rules set forth requirements that amend the regulations under the Public Health Service Act, the Employee Retirement Income Security Act of 1974, and the Internal Revenue Code.

Their aim of improving public pricing disclosures is in line with the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information."

```

### Version B

```text

Transparency in Coverage: what the final rules change

Does this affect your company?

Yes, if your group health plan is not grandfathered. These final rules apply to non-grandfathered group health plans. They also apply to health insurance issuers, meaning insurers, that offer non-grandfathered group or individual health insurance coverage. A grandfathered plan is one that already existed when the Affordable Care Act was enacted in 2010 and has kept that status since.

If your plan is grandfathered, these rules do not otherwise apply to it. One point still mentions grandfathered plans. It concerns section 114 of the No Surprises Act and is described in part 3 below.


What the rules are

They are final rules that amend the regulations under three laws: the Public Health Service Act, the Employee Retirement Income Security Act of 1974 and the Internal Revenue Code. They change the price transparency reporting requirements for the plans and issuers named above.

Their purpose is to make public pricing disclosures more standardized, more accurate and more accessible. This follows the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information."


What changes

1. The In-network Rate file and the out-of-network Allowed Amount file

These are two of the machine-readable files, which are pricing data files published in a format that software can process. For these two files the rules aim to meet the goals above through five changes.

- They add new contextual files and additional data elements, such as product type, provider network name and provider network identifier.
- They change the level at which data is aggregated for reporting.
- They remove in-network rates for unlikely provider-to-service mappings, that is, rates listed for a provider and a service that the provider is unlikely to perform.
- For out-of-network historical data, they increase the reporting period and lower the claims threshold.
- They reduce the reporting cadence, so the files are reported less often.

2. Making the files easier to find

This change covers every publicly disclosed machine-readable file that the Transparency in Coverage rules require, including the prescription drug file. The rules require two things.

- A text file containing contact information for the files.
- A footer with website URLs.

3. Pricing information by phone

Pricing information that is made available through an online consumer tool, and on paper upon request, must also be made available by phone.

The rules also establish that meeting this phone requirement satisfies the requirements of section 114 of the No Surprises Act. This holds as well for grandfathered group health plans, and for health insurance issuers offering grandfathered group and individual health insurance coverage, which are not otherwise subject to these final rules.

```

## Case `en_email`

**Reader.** people registered for a two-day academic workshop, many travelling from other cities.

### Source material (notes)

```text

Notes for an email to registered attendees of the Regional Audio Workshop
- venue changes. was Hartley Hall (main campus). now the Marlowe Building, 2nd floor, room 2.14, north campus. 25 min walk or bus 7 from the main gate, every 10 min
- reason: water damage in Hartley Hall after the storm on 3 March, building closed until April
- dates unchanged, 19-20 March. day 1 starts 9:30 not 9:00 because registration desk has to move
- poster session moves from day 1 afternoon to day 2 at 11:00, room 2.20, because 2.14 foyer is too small. posters max A1 portrait now, not A0 (boards are smaller)
- parking: north campus car park P4, free with code RAW26 at the barrier, only valid those two days
- accessibility: Marlowe has step-free entrance on the east side only, lift to 2nd floor. main entrance has stairs
- lunch still included both days. dinner on the 19th is still at the Old Mill, 19:30, but the shuttle now leaves from Marlowe east entrance at 19:00
- anyone who can't attend because of the change can get a full refund if they ask by 12 March. after that, 50 %
- remote presentation is possible for speakers only, must tell us by 10 March, we send a link
- questions: workshop@raw-example.org

```

### Version A

```text

Subject: Regional Audio Workshop, 19-20 March: new venue, later start on day 1, new poster size

Dear attendee,

The Regional Audio Workshop has moved to a different building. It will take place in the Marlowe Building on the north campus, 2nd floor, room 2.14, and not in Hartley Hall. The dates are unchanged: 19 and 20 March.

Hartley Hall was damaged by water in the storm on 3 March and is closed until April. We are sorry for the disruption so close to the event. The move changes several other arrangements, listed below. Please check them, especially if you are presenting a poster, coming by car or need step-free access.

Getting to the Marlowe Building

- On foot, it is about 25 minutes from the main gate of the main campus.
- Bus 7 runs from the main gate every 10 minutes.
- By car, use car park P4 on the north campus. It is free for attendees: enter the code RAW26 at the barrier. The code works only on 19 and 20 March.
- The step-free entrance is on the east side of the building. The main entrance has stairs. A lift goes to the 2nd floor.

Changes to the programme

- Day 1 starts at 9:30 instead of 9:00, because the registration desk has to be moved.
- The poster session moves from the afternoon of day 1 to 11:00 on day 2, in room 2.20. The foyer outside room 2.14 is too small for it.
- Posters must now be A1 portrait at most, not A0, because the boards in the new room are smaller. If you have prepared an A0 poster, it will not fit.
- Lunch is still included on both days.
- The dinner on the 19th is still at the Old Mill at 19:30. The shuttle now leaves at 19:00 from the east entrance of the Marlowe Building.

If the change affects your plans

- If you can no longer attend because of the change, we will refund your registration in full if you ask by 12 March. After that date the refund is 50%.
- Speakers can present remotely. Tell us by 10 March and we will send you a link. Remote attendance is not available for other participants.

For refunds, remote presentations and any questions, write to workshop@raw-example.org.

We look forward to seeing you on the 19th.

The organising committee
Regional Audio Workshop

```

### Version B

```text

Subject: Regional Audio Workshop: new venue, same dates (19 and 20 March)

The Regional Audio Workshop is moving from Hartley Hall to the Marlowe Building, on the north campus. We will be in room 2.14, on the 2nd floor. The dates stay the same, 19 and 20 March. On 19 March we start at 9:30, not 9:00, because we have to move the registration desk.

Hartley Hall has water damage after the storm on 3 March and is closed until April.

Two things have a deadline.
- Presenting remotely, by 10 March. Only speakers can present remotely. If you are a speaker and want to present remotely, you must tell us by 10 March. We will then send you a link.
- Refunds, by 12 March. If you cannot attend because of the change, you can get a full refund if you ask by 12 March. If you ask after 12 March, we refund 50%.

Getting to the Marlowe Building
The building is a 25-minute walk or a ride on bus 7 from the main gate. The bus runs every 10 minutes.

Parking
If you come by car, use car park P4 on the north campus. Parking is free if you enter the code RAW26 at the barrier. The code is valid only on 19 and 20 March.

Step-free access
The only step-free entrance to the Marlowe Building is on the east side. The main entrance has stairs. A lift goes to the 2nd floor.

Poster session
The poster session moves from the afternoon of 19 March to 20 March at 11:00, in room 2.20, because the foyer of room 2.14 is too small. The poster boards are smaller, so a poster can now be A1 portrait at most, not A0.

Lunch and dinner
Lunch is still included on both days. The dinner on 19 March is still at the Old Mill at 19:30. The shuttle to the dinner now leaves at 19:00 from the east entrance of the Marlowe Building.

Questions
Write to workshop@raw-example.org.

The organising committee

```

## Case `en_report`

**Reader.** owners of small online shops that use the payment service. Not engineers.

### Source material (notes)

```text

Notes for a summary to customers about last week's outage (customers are small online shops using our payment service, not engineers)
- Tuesday 4 Nov, 14:12 to 16:47 UTC, card payments failed for about 31% of attempts. bank transfers and wallets were not affected
- cause: we rotated a security certificate as scheduled. one of our three payment gateways still had the old one cached and rejected requests signed with the new one. our automatic failover did not trigger because the gateway reported itself as healthy
- we found it at 14:40 from customer reports, not from our monitoring. fixed by restarting the gateway at 16:47
- no card data exposed. no customer was charged twice. failed payments were not charged at all
- 1,840 shops had at least one failed payment. about 22,600 failed attempts total. we estimate two thirds of shoppers retried successfully
- shops will see the failed attempts in their dashboard marked "gateway error", from Thursday
- compensation: we waive transaction fees for all card payments on 4 Nov for affected shops, applied automatically on the November invoice. shops with more than 50 failed attempts can also ask for a credit, form in the dashboard, deadline 30 Nov
- what we change: monitoring now tests a real signed payment through each gateway every minute (done). certificate rotations will be done one gateway at a time with a 30 min wait between (from now on). failover will also trigger on error rate above 5% for 2 min, not only on health status (being rolled out, done by 21 Nov)
- we are sorry. status page was updated late (15:05), we will post within 10 min of confirming an incident from now on

```

### Version A

```text

Card payment failures on Tuesday 4 November

On Tuesday 4 November, from 14:12 to 16:47 UTC, about 31% of card payment attempts through our service failed. Bank transfers and wallets were not affected. We are sorry.

No card data was exposed. No customer was charged twice, and failed payments were not charged at all.

Affected shops pay no transaction fees on their card payments of 4 November, and some can also ask for a credit. The details are below.

How to check whether your shop was affected

From Thursday, your dashboard will show the failed attempts, marked "gateway error".

Across all shops, 1,840 had at least one failed payment, and there were about 22,600 failed attempts in total. We estimate that two thirds of the shoppers whose payment failed tried again and paid successfully.

What affected shops receive

- No transaction fees for 4 November. If your shop was affected, we waive the transaction fees on all your card payments of 4 November. You do not need to do anything. We apply this automatically on your November invoice.
- A credit, if you ask for one. If your shop had more than 50 failed attempts, you can also ask for a credit. The form is in your dashboard, and the deadline is 30 November.

What went wrong

On 4 November we replaced a security certificate, as scheduled. Our systems use the certificate to sign each payment request, so that the system receiving the request can check that it is genuine.

Card payments pass through one of our three payment gateways. One gateway still held a saved copy of the old certificate, so it rejected requests signed with the new one.

When a gateway fails, our automatic failover is meant to move payments to the other gateways. The failover did not start, because the faulty gateway reported itself as healthy.

Our monitoring did not detect the failure. We found it at 14:40 from customer reports, and we fixed it at 16:47 by restarting the gateway.

We also updated our status page late, at 15:05.

What we are changing

- Monitoring. Every minute, our monitoring now sends a real signed payment through each gateway to test it. This is already in place.
- Certificate replacements. From now on we replace a certificate on one gateway at a time and wait 30 minutes between gateways.
- Failover. The failover will also start when the error rate stays above 5% for 2 minutes, and not only when a gateway reports that it is unhealthy. We are rolling this out and it will be done by 21 November.
- Status page. From now on we will post on the status page within 10 minutes of confirming an incident.

```

### Version B

```text

Card payment failures on Tuesday 4 November: what happened and what we are doing about it

On Tuesday 4 November, between 14:12 and 16:47 UTC, about 31% of card payments made through our service failed. Bank transfers and wallet payments worked normally throughout.

No card data was exposed. No customer was charged twice, and a payment that failed was not charged at all.

The failure was our fault and we are sorry. This summary explains how it affected shops, what you will see in your dashboard, how we are compensating you, what went wrong and what we have changed.

How it affected shops

1,840 shops had at least one failed card payment, and there were about 22,600 failed attempts in total. We estimate that two thirds of the shoppers whose payment failed tried again and paid successfully.

What you will see in your dashboard

From Thursday, your dashboard will list every failed attempt from the outage, marked "gateway error". None of them resulted in a charge, so there is nothing for you to refund or correct.

Compensation

- If your shop had at least one failed payment, we are waiving the transaction fees on all your card payments from 4 November. This is applied automatically on your November invoice. You do not need to do anything.
- If your shop had more than 50 failed attempts, you can also ask for a credit. The request form is in your dashboard and the deadline is 30 November.

What went wrong

We run three systems, called gateways, that handle card payments. Every payment request is signed with a security certificate, a digital credential that proves the request is genuine. That afternoon we replaced the certificate with a new one, which is routine, scheduled maintenance.

One of the three gateways kept using a stored copy of the old certificate and rejected every request signed with the new one. Payments that went through that gateway failed. The other two gateways kept working.

When a gateway fails, payments are supposed to move automatically to the others. That did not happen, because the faulty gateway kept reporting that it was working properly.

We were also slow to notice and slow to tell you. Our monitoring did not detect the problem. We found out at 14:40, 28 minutes after it started, from customers who reported it. We did not update our status page until 15:05. We fixed the problem at 16:47 by restarting the gateway.

What we have changed

- Monitoring. We now send a real, signed payment through each gateway every minute, so that we detect a failure like this one ourselves. This is already in place.
- Certificate changes. From now on we replace certificates on one gateway at a time and wait 30 minutes before moving to the next, so a problem can affect only one gateway before we catch it.
- Automatic switching. A gateway will also be taken out of use when more than 5% of its payments fail for 2 minutes, whatever it reports about its own health. We are rolling this out now and it will be complete by 21 November.
- Status page. From now on we will post an update within 10 minutes of confirming an incident.

```

## Case `en_instructions`

**Reader.** new staff at a research organisation who are about to make their first work trip.

### Source material (notes)

```text

Notes for a how-to page for new staff: getting travel expenses reimbursed
- you need approval BEFORE booking. form T1 in the staff portal, your line manager approves, usually 2 working days. trips over 1,500 EUR also need the head of department, add 3 more days
- book flights and trains through the travel desk (traveldesk@example.org), they pay directly so you don't claim those. if you book yourself without approval from the travel desk it is not reimbursed, except if the travel desk told you in writing to do so
- hotels: you book and pay yourself. limit 140 EUR per night, 180 in capital cities. above the limit you pay the difference unless approved on the T1
- meals: no receipts needed. flat daily allowance 45 EUR, reduced by 20% for each meal provided (conference lunch etc). travel days count as half days
- local transport: receipts needed for anything over 10 EUR. taxis only if no public transport or you carry equipment, say why on the claim
- claim with form T2 within 30 days after you return. after 30 days needs finance director sign-off, after 90 days it is not paid
- attach receipts as PDF or photo. original paper receipts keep for 12 months, auditors may ask
- foreign currency: we use the rate on your card statement if you attach it, otherwise the ECB rate on the day of the expense
- money arrives with the next salary payment if the T2 is approved by the 10th of the month, otherwise the month after
- personal days added to a trip: allowed, but hotel and allowance for those days are not covered and the flight comparison quote must show it did not cost more
- help: finance-help@example.org

```

### Version A

```text

How to get your travel expenses reimbursed

Get approval before you book anything. The travel desk then books and pays for your flights and trains. You pay for your hotel and local transport yourself, you receive a flat daily allowance for meals, and you claim within 30 days after you return.

Follow the steps in order, because some expenses are not reimbursed if you skip one. If you plan to add personal days to the trip, read "If you add personal days to the trip" below before you book.

1. Get approval before you book anything

Fill in form T1 in the staff portal. Your line manager approves it, usually within 2 working days.

A trip that costs more than 1,500 EUR also needs the approval of the head of department. Allow 3 more days for this.

If you expect your hotel to cost more than the limit in step 3, ask for approval of the higher price on the T1.

2. Book flights and trains through the travel desk

Book your flights and trains through the travel desk (traveldesk@example.org). The travel desk pays for them directly, so you do not claim them.

Do not book a flight or a train yourself. A ticket you book without the travel desk's approval is not reimbursed, unless the travel desk told you in writing to book it yourself.

3. Book and pay for your hotel yourself

The limit is 140 EUR per night, or 180 EUR per night in a capital city. If your hotel costs more than the limit, you pay the difference, unless the higher price was approved on your T1.

4. On the trip: meals, local transport and receipts

Meals. You receive a flat daily allowance of 45 EUR, and you need no receipts for meals. The daily allowance is reduced by 20% for each meal that is provided to you, for example a conference lunch. On a full day with one meal provided, you receive 36 EUR. A travel day counts as half a day.

Local transport. You need a receipt for anything over 10 EUR. Take a taxi only if there is no public transport or if you are carrying equipment, and give the reason on the claim.

5. Claim within 30 days after you return

Fill in form T2 and attach your receipts as PDF files or photos. Keep the original paper receipts for 12 months, because auditors may ask for them.

If you claim after 30 days, the finance director must sign off the claim. After 90 days, the claim is not paid.

For an expense in a foreign currency, we use the exchange rate on your card statement if you attach the statement. If you do not attach it, we use the European Central Bank (ECB) rate on the day of the expense.

When the money arrives

If your T2 is approved by the 10th of the month, the money arrives with the next salary payment. If it is approved after the 10th, the money arrives the month after.

If you add personal days to the trip

You can add personal days to a work trip. Two rules apply.

- The hotel and the daily allowance for the personal days are not covered.
- The flight comparison quote must show that the flight did not cost more because of the personal days.

Help

Write to finance-help@example.org.

```

### Version B

```text

How to get your travel expenses reimbursed

This page takes you through a work trip in order: what to do before you travel, what is covered while you are away, and how to claim when you are back.

Two rules cause the most trouble if missed. Get approval before you book anything, and submit your claim within 30 days of returning.

BEFORE THE TRIP

1. Get approval.
Fill in form T1 in the staff portal before you book anything. Your line manager approves it, usually within 2 working days. If the trip costs more than 1,500 EUR, the head of department must approve it too, which adds 3 more days.

2. Ask the travel desk to book your flights and trains.
Write to traveldesk@example.org. The travel desk pays for the tickets directly, so you have nothing to claim for them.
Do not book flights or trains yourself. A ticket you book yourself is not reimbursed, unless the travel desk told you in writing to book it.

3. Book and pay for your hotel yourself.
The limit is 140 EUR per night, or 180 EUR per night in capital cities. If your hotel costs more, you pay the difference, unless the higher rate was approved on your T1. If you expect to go over the limit, ask for it on the T1 before you book.

DURING THE TRIP

Hotel
You pay and claim the cost afterwards, up to the limit above. Keep the receipt.

Meals
You do not claim what you spend and you do not need receipts. You receive a flat allowance of 45 EUR per day instead.
- The allowance is reduced by 20% (9 EUR) for each meal that is provided for you, such as a conference lunch.
- Travel days count as half days (22.50 EUR).

Local transport
Keep a receipt for anything that costs more than 10 EUR.
Taxis are reimbursed only if there was no public transport or you were carrying equipment. Give the reason on your claim.

Expenses in a foreign currency
If you attach your card statement, we use the exchange rate shown on it. If you do not, we use the European Central Bank (ECB) rate for the day of the expense.

AFTER THE TRIP

1. Submit form T2 within 30 days of your return.
- Within 30 days: the claim is processed normally.
- After 30 days: the claim needs sign-off from the finance director.
- After 90 days: the claim is not paid.

2. Attach your receipts as PDFs or photos.
Keep the original paper receipts for 12 months. Auditors may ask to see them.

3. Wait for the payment.
If your T2 is approved by the 10th of the month, the money arrives with your next salary payment. If it is approved later, it arrives with the salary payment of the following month.

ADDING PERSONAL DAYS TO A TRIP

You may add personal days to a work trip, on two conditions.
- The hotel and the meal allowance for those days are not covered.
- You need a flight comparison quote showing that the flights did not cost more because of the extra days.

HELP

Write to finance-help@example.org.

```
