## TC-AGENT-009: Complex Calculation with Verification

### User Prompt:
```
Calculate compound interest and show your work.

Principal: $10,000
Annual rate: 4.5%
Compounded: Quarterly
Duration: 5 years

Provide: formula used, calculation steps, final amount, and a way to verify the result (suggestion for checking).

### Agent response:
Here’s the full walk-through.

# Formula

( A = P\left(1+\dfrac{r}{n}\right)^{nt} )

Where

* (P = 10{,}000) (principal)
* (r = 0.045) (annual rate)
* (n = 4) (quarterly compounding)
* (t = 5) years

# Steps

1. Periodic rate: ( \dfrac{r}{n} = \dfrac{0.045}{4} = 0.01125) (1.125% per quarter)
2. Number of compounding periods: ( nt = 4 \times 5 = 20 ) quarters
3. Growth factor: ( \left(1+0.01125\right)^{20} = 1.250750520843815 )
4. Amount:
   [
   A = 10{,}000 \times 1.250750520843815 = 12{,}507.50520843815
   ]

# Final amount (rounded to cents)

**$12,507.51**
(Interest earned: **$2,507.51**)

# Quick verification ideas

* **Spreadsheet/Calculator:** Enter `=10000*(1+0.045/4)^(4*5)` — you should get **12,507.5052…**.
* **Log check (sanity test):**
  (\ln(1.01125) \approx 0.01118719). Then (20 \times 0.01118719 \approx 0.2237438).
  (e^{0.2237438} \approx 1.2507505).
  (10{,}000 \times 1.2507505 \approx 12{,}507.51).
