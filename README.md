# Gali Signal

**See free parking from your scooter seat. No app, no payment.**
A zero-app, zero-cost live parking signal that makes Nagpur's hidden side-lane parking visible and trusted. Built for Junction 2027, Problem 1: *Hidden Parking in Nagpur's Side Lanes*. Team Tactix.

- Demo video: ADD YOUR VIDEO LINK HERE (screen recording of `animations/gali-signal-explainer-animation.html`)
- Live demo: ADD YOUR GITHUB PAGES LINK HERE (`https://<username>.github.io/gali-signal/`)

## The problem
On Sitabuldi, Dharampeth and Sadar main roads, kerb parking narrows the road and traffic chokes, while nearby side lanes sit empty. Drivers can't see the space, can't tell if it is free, and don't trust it.

## The solution
**Layer 1: base kit for every lane (works with zero technology)**
- NMC-marked arrow sign on the main road: "P → Free Parking, 50 m" (Marathi, Hindi, English)
- Numbered, painted bays
- Convex mirror at the lane mouth so drivers can see inside from the road

**Layer 2: junction signal board, only at busy junctions**
- One LED board lists every nearby lane with free spaces and arrows
- A low-cost camera counts **currently occupied bays** (not entries and exits), so errors cannot build up
- Only a number is sent, no images
- Camera offline, lane blocked, or data older than 3 minutes: the board falls back to the plain arrow instead of showing a number it cannot trust
- If all lanes are full it points onward: "ALL FULL. NEXT: LOT 2, 400 m →"

Free for commuters. Shop sponsor slots on the board fund upkeep.

## What is in this repo
| Path | What it is |
|---|---|
| `index.html` | Live junction board (LED-style) |
| `admin.html` | Admin portal: lane status, overrides, messages, sponsors, audit |
| `js/store.js` | Shared state and the "never show an untrusted number" rule |
| `camera/counter.py` | Proof-of-concept bay counter (OpenCV) |
| `animations/gali-signal-explainer-animation.html` | Explainer animation: Sitabuldi-style street, convex mirror optics, camera-to-board IoT flow, live diversion |
| `docs/PILOT_PLAN.md` | Cost, awareness plan, metrics, scale-up |

## Run it
Open `index.html` and `admin.html` in the same browser (two tabs). Change a lane or tick "Simulate cameras" in the admin portal and the board updates live.
Hosting: Settings → Pages → deploy from `main` branch. No build step.

Camera script:
```
pip install -r camera/requirements.txt
python camera/counter.py --empty empty.jpg --frame now.jpg
```
Edit `camera/bays.json` to match your bay boxes.

## Honest prototype boundaries
- Board and admin share state through browser `localStorage`, so they only sync in the same browser. A real deployment would use Firebase or Supabase, with camera devices posting counts to it.
- `counter.py` is a proof of concept and has not been field-tested. Thresholds need tuning per lane, lighting and camera angle.
- Costs and the roughly 2-second update time are estimates, to be verified in the pilot.
- Animations use an illustrative layout, not a survey of the real street.
- Occupancy chart in the admin portal is sample data.

## How we will know it works
Kerb-parked vehicles per hour on the main road (same hour, before and after), driver search time, lane occupancy %, and board accuracy against weekly manual audits.

## Roadmap
1. Pilot: 1 junction and about 10 lanes near Sitabuldi
2. Dharampeth and Sadar, plus a WhatsApp number for occasional visitors
3. NMC data feed, and pricing or formalising of heavily used lanes

## Team
Tactix: ADD MEMBER NAMES

## License
MIT
