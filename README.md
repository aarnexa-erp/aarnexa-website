# Aarnexa website (aarnexa.com)

The public sales website of Aarnexa Solutions: Home, Features, Pricing, Contact / Book demo.
Plain HTML, no build step. Hosted on GitHub Pages; `CNAME` holds the domain.

- The demo form posts to Web3Forms, which emails each request to demo@aarnexa.com.
  The Web3Forms access key in `contact.html` is public by design (it can only send form messages to that inbox).
- The ERP itself lives at https://erp.aarnexa.com (separate, private repo).
