---
layout: archive
permalink: /projects/
title: "Projects"
excerpt: "Public code and analysis: a difference-in-differences study of Airbnb regulation, and a flight-history data pipeline."
author_profile: true
---

Work I can show publicly. Most of what I build day to day is proprietary, so
these are the independent projects where the code and the method are open.

## Does a small regulatory burden reshape a short-term rental market?

**Difference-in-differences · R, Python, Stata**

In September 2019 Montréal added a modest registration requirement for Airbnb
hosts. I treated it as a natural experiment to ask how much friction it takes to
change who lists a property at all.

* **Design** — Montréal, QC as the treated city; Victoria, BC as the control;
  a monthly panel spanning the policy change, with listing controls and month
  dummies added progressively across four specifications.
* **Data** — listing-level, calendar-level and cumulative review data scraped
  monthly from InsideAirbnb, with gaps backfilled from the Internet Archive.
* **Result** — the policy is associated with roughly **645–660 fewer listings**
  in Montréal relative to control, significant at the 1% level and stable across
  all four specifications.
* **Open question** — which channel carries the effect: minimum-night
  requirements, single-unit hosts, or superhosts.

Standard errors are clustered; regression tables are generated straight to LaTeX
via Stargazer.

[Code and notebooks on GitHub](https://github.com/prubinstreit/AirBnb) ·
[Presentation slides (PDF)](https://github.com/prubinstreit/AirBnb/blob/main/Airbnb%20Presentation%20Nov%202021.pdf)

## Flight Passport — a personal flight-history pipeline

**Python · pandas · folium/Leaflet**

A pipeline that turns twenty years of calendar exports into an interactive map:
it parses flight events out of `.ics` files, geocodes each airport, enriches legs
with airline and aircraft metadata, and renders great-circle routes to a
self-contained HTML map. 450 flights, 534,070 miles, 100 airports, 47 countries.

[Explore the interactive map](/passion-projects/) ·
[Published output on GitHub](https://github.com/prubinstreit/flight-map)

---

More on [GitHub](https://github.com/prubinstreit).
