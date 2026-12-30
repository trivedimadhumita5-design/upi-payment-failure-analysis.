# UPI Payment Failure Analysis (Simulated Data)

## Problem
Why do UPI payments fail, how much value is at risk, and what should be fixed first?

## Data
104,384 simulated payment attempts created with Python. These are not real bank results, and the patterns were built into the data.

## Tools
Python, MySQL, Power BI

## Findings
- 6,871 attempts failed (6.58%).
- First-attempt failures were 11.2% from 7 pm to 10 pm, against 5.1% at other hours.
- 57.5% of first-time failures succeeded on retry.
- About ₹16.3 lakh was not recovered.
- Bank timeout was the top failure reason, and Bank D had the highest failure rate.

## Recommendations
- Investigate evening bank timeouts first.
- Offer another linked bank account when a payment times out.
- Monitor failure rates by bank and hour.

## Limitations
Simulated data. A retry is assumed to be the same user and amount within 5 minutes.

![Dashboard](![dashboard.png](c:\Users\Lenovo.DESKTOP-5N07RC9\Pictures\Screenshots\Screenshot 2026-12-14 152444.png))