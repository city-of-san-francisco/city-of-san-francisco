# The Spark Hack Series | Presented by NVIDIA

- **Location**: [Antler HQ, San Francisco, CA](https://www.google.com/maps/dir//Antler,+144+Townsend+St,+San+Francisco,+CA+94107/@37.7577,-122.4376,12z/data=!4m8!4m7!1m0!1m5!1m1!1s0x808f7f00713de513:0x4f06de356ce0e71e!2m2!1d-122.391664!2d37.7799211?entry=ttu&g_ep=EgoyMDI2MDEyMC4wIKXMDSoASAFQAw%3D%3D)
- **Dates**: January 23–25
- **Format**: In person

**Welcome to The Spark Hack Series – San Francisco, hosted by NVIDIA, Dell, Arm, and Antler!** We’re excited to host a diverse group of builders for a weekend.

## Table of Contents

- [Hacker Resources](#hacker-resources)
- [Discord](#discord)
- [Submitting](#submitting)
- [Getting Situated](#getting-situated)
- [Build Challenges](#build-challenges)
  - [Challenge Tracks](#challenge-tracks)
  - [Bounties](#bounties)
- [Judging Criteria](#judging-criteria)
- [Submission Checklist](#submission-checklist)
- [Agenda](#agenda)
  - [Day 1 (Jan 23)](#day-1-jan-23)
  - [Day 2 (Jan 24)](#day-2-jan-24)
  - [Day 3 (Jan 25)](#day-3-jan-25)
- [Sponsors](#sponsors)
- [Questions](#questions)

## Hacker Resources

- [Demo Video Instructions](https://www.notion.so/Demo-Video-Instructions-2f0f567d17cc819e9335f29c78ed3fbc?pvs=21)
- [DGX Spark Playbooks](https://www.notion.so/DGX-Spark-Playbooks-2f0f567d17cc814ca07dcc834f6915de?pvs=21)
- [DGX Spark Livestreams](https://www.notion.so/DGX-Spark-Livestreams-2f0f567d17cc818182ced36fe52d93f5?pvs=21)
- [Dell Resources](https://www.notion.so/Dell-Resources-2f1f567d17cc806ca880f3cd230512a5?pvs=21)
- [Arm Resources](https://www.notion.so/Arm-Resources-2f2f567d17cc80e380e4f8da98bc03f8?pvs=21)

## Discord

Join ASAP—this is the easiest way to communicate with the team, get updates, and connect with other hackers.

- **Discord**: [Join The Discord](https://discord.gg/nvidiadeveloper)
- **Tip**: Introduce yourself in `#introductions` and you’ll be added to the private channel for the hackathon.

## Submitting

- **Submit your project**: Link coming

## Getting Situated

- **WiFi**: [Wifi](https://www.notion.so/Wifi-2f0f567d17cc81aa9edffaadec52cf25?pvs=21)

## Build Challenges

### Context

All submissions must align with one of the three Challenge Tracks below. Leveraging [open data from the City of San Francisco](https://data.sfgov.org/), these tracks guide submissions across diverse facets of urban life and community growth.

Each track defines a theme of impact, not the scope of your idea—teams are free to build any solution using any of the open datasets linked above.

### Challenge Tracks

#### 1. Human Impact

- **Focus**: Enhancing the health, safety, and economic well-being of SF residents.
- **The Goal**: Use data to build tools that improve individual lives, streamline access to social services, or promote economic equity.
- **Example dataset categories**: *Health & Social Services, Public Safety, Economy & Community, Housing & Buildings.*

#### 2. Environmental Impact

- **Focus**: Driving sustainability, urban resilience, and smarter resource management.
- **The Goal**: Address the “green” future of the city by optimizing how we use energy, manage waste, and move through urban spaces.
- **Example dataset categories**: *Energy & Environment, Transportation, City Infrastructure, Geographic Locations.*

#### 3. Cultural Impact

- **Focus**: Celebrating the soul of San Francisco through arts, recreation, and community identity.
- **The Goal**: Use data to make the city’s rich cultural and recreational offerings more accessible, or to preserve the history of its unique neighborhoods.
- **Example dataset categories**: *Culture and Recreation, Economy & Community (Small Business), Film Commission, Geographic Data.*

### Bounties

- [Best Use of NVIDIA Nemotron](https://www.notion.so/Best-Use-of-NVIDIA-Nemotron-2f1f567d17cc80b29204f38b8ca6deb5?pvs=21)
- [Arm Architecture Innovation](https://www.notion.so/Arm-Architecture-Innovation-2f1f567d17cc804ab6dae4fa8555bcc9?pvs=21)
- [Prime Intellect Bounty – Best Use of Verifiers](https://www.notion.so/Prime-Intellect-Bounty-Best-Use-of-Verifiers-2f1f567d17cc809586d2d689b9f0af6d?pvs=21)

## Judging Criteria

### Philosophy

We are judging **Systems Engineering**. A winning project isn’t just a slide deck or a simple API wrapper; it is a functioning system that ingests raw data, processes it locally using the DGX Spark, and produces a valuable result.

### The Scoring Breakdown (100 Points Total)

#### 1. Technical Execution & Completeness (30 Points)

*Did they actually build a working, complex system?*

- **15 pts – Completeness**: Does the system successfully complete the full data workflow without crashing?
- **15 pts – Technical Depth**: Is there significant engineering “under the hood”? Did they build a complex pipeline (e.g., simulation, RAG, fine-tuning, or custom logic) rather than just a simple static dashboard or basic API wrapper?

#### 2. NVIDIA Ecosystem & Spark Utility (30 Points)

*Did they leverage the unique hardware and software provided?*

- **15 pts – The Stack**: Did they use at least one major NVIDIA library/tool? (e.g., **NIMs**, **RAPIDS**, **cuOpt**, **Modulus**, **NeMo Models**).
  - *Note: Merely calling GPT-4 via API gets 0 points here.*
- **15 pts – The “Spark Story”**: Can they articulate **why** this runs better on a DGX Spark?
  - *Examples:* “We used the 128GB Unified Memory to hold the video buffer and the LLM context simultaneously” or “We ran inference locally to ensure privacy/latency.”

#### 3. Value & Impact (20 Points)

*Is the solution actually useful?*

- **10 pts – Insight Quality**: Is the insight non-obvious and valuable? (e.g., “Traffic jams happen at 5 PM” is obvious. “Rain causes specific stalls on this specific ramp” is valuable.)
- **10 pts – Usability**: Could a real City Planner, or Factory Foreman actually use this tool to make a decision tomorrow?

#### 4. Innovation & Execution (20 Points)

*Did they push the boundaries?*

- **10 pts – Creativity**: Did they combine data or models in a novel way? (e.g., using vision models to “read” traffic maps)
- **10 pts – Performance**: Did they optimize the system for speed or scale? (e.g., “We optimized the simulation to run at 50x real-time speed”)

## Submission Checklist

- [Submission Checklist](https://www.notion.so/Submission-Checklist-2f0f567d17cc810fa758fd33c1668e9c?pvs=21)

## Agenda

### Day 1 (Jan 23)

- **5:00–5:30 PM** — [Doors Open + Check-in](https://www.notion.so/Doors-Open-Check-in-2f0f567d17cc81988e46e980a02d4c09?pvs=21)
- **5:45–6:05 PM** — [Kick Off: Welcome & Hackathon Intro](https://www.notion.so/Kick-Off-Welcome-Hackathon-Intro-2f0f567d17cc811db0affdb209933d34?pvs=21)
- **6:05–6:20 PM** — [DGX Spark Overview](https://www.notion.so/DGX-Spark-Overview-2f0f567d17cc81ce8dc8fa802a56f35a?pvs=21)
- **6:20–6:45 PM** — [DGX Spark Workshop from Arm](https://www.notion.so/DGX-Spark-Workshop-from-Arm-2f1f567d17cc81fba2d3cfccec336aa1?pvs=21)
- **6:45–8:00 PM** — [Team formation, DGX Spark Checkout](https://www.notion.so/Team-formation-DGX-Spark-Checkout-2f0f567d17cc81b8b42ccfc0e33babab?pvs=21)
- **8:00–9:00 PM** — [Dinner Served](https://www.notion.so/Dinner-Served-2f0f567d17cc811bbe05f158d0e6054f?pvs=21)
- **9:00 PM onwards** — [Hacking Begins](https://www.notion.so/Hacking-Begins-2f0f567d17cc818eaa4ffa8030fc592d?pvs=21)

### Day 2 (Jan 24)

- **8:30–9:30 AM** — [Breakfast](https://www.notion.so/Breakfast-2f0f567d17cc81e1a51ce4e5ac9949e9?pvs=21)
- **9:30 AM onwards** — [Continue Hacking](https://www.notion.so/Continue-Hacking-2f0f567d17cc812e872ed83967aaea4d?pvs=21)
- **12:30–2:30 PM** — [Lunch Served](https://www.notion.so/Lunch-Served-2f0f567d17cc81729e33db3e72ff3a24?pvs=21)
- **6:30–7:00 PM** — [Progress Checkin](https://www.notion.so/Progress-Checkin-2f0f567d17cc81bcb727f2dc71600e90?pvs=21)
- **7:00 PM** — [Dinner Served](https://www.notion.so/Dinner-Served-2f0f567d17cc811f81c4c9419e48985f?pvs=21)
- **7:00 PM onwards** — [Overnight Hacking](https://www.notion.so/Overnight-Hacking-2f0f567d17cc8141a19ff6f36d485b5e?pvs=21)

### Day 3 (Jan 25)

- **8:30–9:30 AM** — [Breakfast](https://www.notion.so/Breakfast-2f0f567d17cc8123be91e7476d50dcc0?pvs=21)
- **11:00 AM** — [Code Freeze – Submissions Due!](https://www.notion.so/Code-Freeze-Submissions-Due-2f0f567d17cc8138a4d2e9b86fc7d818?pvs=21)
- **11:00 AM–12:30 PM** — [Hack Fair Station Setup](https://www.notion.so/Hack-Fair-Station-Setup-2f0f567d17cc8146a0f2f744ff5c73f5?pvs=21)
- **11:30–11:45 AM** — [NVIDIA Developer Roundtable](https://www.notion.so/NVIDIA-Developer-Roundtable-2f0f567d17cc814cafe7e22ebef6ec76?pvs=21)
- **11:45 AM–12:30 PM** — [NVIDIA Developer Roundtable](https://www.notion.so/NVIDIA-Developer-Roundtable-2f0f567d17cc8195a502d4f6ef311eb2?pvs=21)
- **12:00–2:30 PM** — [Judging](https://www.notion.so/Judging-2f0f567d17cc81eeb1c8db3d6056c4d6?pvs=21)
- **12:30–4:00 PM** — [Hack Fair & Public Voting](https://www.notion.so/Hack-Fair-Public-Voting-2f0f567d17cc81f2a62df15686c70979?pvs=21)
- **4:00–5:00 PM** — [Finale: NVIDIA Keynote, Awards, Winner Demos](https://www.notion.so/Finale-NVIDIA-Keynote-Awards-Winner-Demos-2f0f567d17cc811dbc93ff2a0e63dc74?pvs=21)

## Sponsors

- [Thank you to our Sponsors!](https://www.notion.so/2f0f567d17cc813db052d9d016dc102a?pvs=21)

## Questions

If you have any questions, please reach out on Discord:

- [Developer Discord (alt invite)](https://discord.gg/kzBChvAc)