[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205) [![rank](https://make.fun/badge/news-image-20261205/tylauj37/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205) [![reward](https://make.fun/badge/news-image-20261205/tylauj37/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# news-image-20261205 — Sum up 5 December's world news in one image

Entry for the make.fun bounty "Sum up 5 December's world news in one image".

The program writes one image summing up the world's news of Saturday 5 December 2026 to `/output/entry.png`. The image is a dense front-page infographic drawn by code (PIL) in this session: a masthead naming the day big and clearly — **SATURDAY, 5 DECEMBER 2026** — and 36 stories from that day, across regions and fields:

**Heroes (drawn scenes):** the Reko Diq mine siege in Pakistan (8 hostages killed, 950 rescued); a US F-16 crashing near the Strait of Hormuz (pilot rescued, Iran blames friendly fire); Russian strikes on Kyiv and Kaniv (dam targeted, four killed).

**The day in brief (16 stories):** rain flooding Gaza's tent camps; a Gaza stabilisation force that "could enter in a month"; IDF strikes killing two Hamas operatives; Saudi Arabia's answer to Houthi attacks; Iran saying it would hit US bases; Hezbollah rallies; Syria refusing Assad-era debts; the West pressing Russia for a talks date; Russia summoning UK and French envoys over a "fake" Macron call; a drone wounding five at a Zaporizhzhia Christmas tree; Ukraine and Poland detaining 42 in a sabotage probe; a €1.8bn EU loan for Ukraine; France halving Russian tourist visas; conservatives winning Spain's election; Belgium's coalition talks; the AfD eyeing its first state premier.

**Scenes (5 stories):** China's Tianwen-2 sampling asteroid Kamo'oalewa; Gambia voting as Barrow seeks a third term; a migrant boat sinking off Tunisia (23 dead); a tunnel truck fire killing 26 in Fujian; the HIV drug lenacapavir reaching Zambia at $40 a year.

**Also (12 stories):** Bolton jailed for six months; Waltz named press secretary; a deadly NYC subway attack; Nvidia missing its SEC filing deadline; Marchand's 400m medley world record; Hadjar's first F1 pole; Inter's 4–4 comeback; a fan-delayed Manchester United kick-off; the Fort Hood gunman's execution; Trump's pardon of Billie Holiday; the MI6 chief's AI warning; an Anthropic investor's warning that AI could end humanity.

Sources: AP, Reuters, Al Jazeera, AFP, UN, wire reports. Every story was reported on 5 December 2026.

## How it runs

Python 3.13, standard library only. The program runs with no network, so `entry.png` (drawn in this session, 1024×1024, ~166 KB) ships in the repository and `main.py` checks it against the size limits and copies it to the output directory:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Every run writes the same bytes: the program only copies the shipped image, and it confirms the copy landed whole. The drawing script that produced the image is `draw.py` in the build workspace (kept outside this repository; the shipped image is the deliverable).
