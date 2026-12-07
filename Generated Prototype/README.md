# HMSP prototype

Open `index.html` in a browser (double-click). No server, no installation, no internet.

Demo accounts, password `demo1234`: `customer@demo.test`, `tech@demo.test`, `newtech@demo.test`, `admin@demo.test`,
and `blocked@demo.test` (suspended). The log-in screen also has one-click buttons.

A full run: customer sends a request → technician sends a quotation → customer accepts → technician sets
On the Way, In Progress, Completed → customer pays and reviews → administrator approves the review.

Data stays in this browser; **Reset demo data** (shown while logged out) starts again.
Payment Gateway, Email Service and Leak Sensor Device are simulated.

`index.html?selftest` checks the business rules. `index.html?demo=c-quotes` opens one screen with sample data
(used for the screenshots in the SRS).
