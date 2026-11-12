# en_report · working notes

## 1. Ficha
1. Reader. Owners of small online shops that take payments through the service. Not engineers. They know their dashboard, their invoice and what a card payment is. They do not know certificate, gateway, failover or monitoring.
2. Purpose. Know whether their shop was hit and whether shoppers' cards and money are safe. Know what they get and what they have to do (nothing for the fees, a form by 30 November for the credit). Judge whether it can happen again.
3. How they read. Once, skimming. Some only the top.
4. English, "you" and "we", plain register, an apology said once.
5. Mode `redactar`. Source of truth is the notes.

## 2. Inventory of the notes
1. Tuesday 4 Nov, 14:12 to 16:47 UTC. Card payments failed for about 31 % of attempts.
2. Bank transfers and wallets not affected.
3. Cause. A security certificate was rotated as scheduled. One of three payment gateways still had the old one cached and rejected requests signed with the new one.
4. Automatic failover did not trigger because the gateway reported itself as healthy.
5. Found at 14:40 from customer reports, not from monitoring.
6. Fixed at 16:47 by restarting the gateway.
7. No card data exposed. No customer charged twice. Failed payments not charged at all.
8. 1,840 shops had at least one failed payment. About 22,600 failed attempts. Estimate, two thirds of shoppers retried successfully.
9. From Thursday, shops see the failed attempts in the dashboard marked "gateway error". Relative date.
10. Transaction fees waived for all card payments on 4 Nov for affected shops, automatically on the November invoice. "Affected shops" is not defined.
11. Shops with more than 50 failed attempts can also ask for a credit. Form in the dashboard. Deadline 30 Nov. Amount not given.
12. Change, monitoring tests a real signed payment through each gateway every minute. Done.
13. Change, certificate rotations one gateway at a time with a 30 min wait between. From now on.
14. Change, failover also triggers on error rate above 5 % for 2 min, not only on health status. Being rolled out, done by 21 Nov. Whose error rate is not said.
15. We are sorry.
16. Status page updated late (15:05). From now on a post within 10 min of confirming an incident.

## Main point
On 4 November about a third of card payments failed for two and a half hours. No one was charged wrongly and no card data leaked. Affected shops pay no card fees for that day and some can ask for a credit by 30 November.

## Outline
1. What happened, what was not affected, apology.
2. What did not go wrong (data, double charges).
3. One sentence on compensation, pointing down.
4. How to check your shop, and the scale.
5. What affected shops receive, with what to do and by when.
6. What went wrong, in the order it happened, with each term explained where it appears.
7. What we are changing, one item per change with its status.

The reader's order, not the incident's. The cause comes after what the shop owner has to check and do.

## 3. Reading as the reader
- First draft had three sentences of compensation at the top and the same again in its section. Cause D-05. The top keeps one sentence, the section has the detail once.
- The top spoke of "affected shops ... they", the section too. The reader is the shop owner. Section now says "your shop", "you" (T-01).
- "Rotated", "cached", "failover", "health status". Cause L-02 and L-12. "Replaced", "held a saved copy", failover explained in the sentence that introduces it, "reports that it is unhealthy". "Certificate" and "gateway" kept and explained, because the dashboard label is "gateway error".
- "This is done" read oddly as a status. Now "This is already in place".
- Trip that stays. "Affected" is not defined in the notes. Kept, flagged.
- Trip that stays. UTC. The notes give no other time zone. Kept.

## 4. Fidelity
Mechanical check, final run. No differences in figures, quotations or addresses.
- Nombres propios. "Tuesday" twice, in the title and the first sentence.
- Negaciones. "no" twice more. "pay no transaction fees" and "No transaction fees" restate "waive".
- Condiciones. "if" and "when" are the conditions of the notes written out (shops with more than 50, error rate above 5 %, not only on health status) and the explanation of failover.
- Obligación. "can" twice (the notes have it once, repeated in the top summary). "need to" is "You do not need to do anything", which restates "applied automatically".
- Cuantificadores. "about" once less because the heading line of the notes ("about last week's outage") is not a claim. "all" is "all card payments" and "across all shops". "each" is in the added explanation of the certificate. "some" is "some can also ask for a credit", a summary of claim 11.

Claim by claim. 1 same. 2 same. 3 same, with "rotated" as "replaced" and "cached" as "held a saved copy". 4 same. 5 same. 6 same. 7 same. 8 same, "shoppers" made explicit as the shoppers whose payment failed. 9 same, "from Thursday" kept. 10 same, "affected shops" kept undefined. 11 same. 12 same. 13 same. 14 same. 15 same. 16 same.
Additions, all explanations for a non-engineer. What the certificate is for. That card payments pass through one of the three gateways. What the failover is meant to do. "Our monitoring did not detect the failure" restates "not from our monitoring".
