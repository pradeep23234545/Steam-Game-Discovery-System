# Brag Plan: Steam Game Discovery System

## What is this app?
An interactive Streamlit-based game recommendation and analytics dashboard that helps users discover Steam games from 10,000+ titles using genre/player-style/price filters, personalized recommendations, Game DNA radar charts, and a PCA-powered similarity map.

## The angle
A dark neon gaming analytics showcase — serious product, striking visuals. Not a parody, not chaotic. The hook is the interface itself: a midnight purple/rose gradient world where every card glows, every chart breathes, and the similarity map reveals hidden connections between games. The joke (if any) is that this much analytics power runs in a single Python file.

## Hook (first 2-3 seconds)
Black screen → single pulsing neon line draws the hero banner: **"Discover Your Next Favorite Game"** in Russo One, gradient text clipping from white → purple → rose. The stat chips (10,000+ games • Smart recommendations • Deep analytics) snap in one by one on beat. A single deep bell (`impactBell_heavy_000`) marks the hero lock.

## Key moments (the middle)
1. **Sidebar filter simulation** (3s): Genre dropdown → Player Style → Price slider → Free-to-Play toggle. Each interaction gets a crisp `interface/click_001`. Filtered count updates live: "10,001 → 2,847 games".
2. **Game card grid reveal** (3s): Four cards slide in staggered (casino/card-slide-1), each showing header image, genre chips, price badge (shimmer), rating bar, playtime/positive stats. Hover lift on card 2.
3. **Game DNA radar chart** (2.5s): Select "Elden Ring" → radar chart draws its 5-axis genre profile (Action/Adventure/RPG/Strategy/Multiplayer) with animated fill. Tooltip: "Deep, time-sinking adventure".
4. **PCA Similarity Map** (3s): Scatter plot appears — 500+ games as colored dots by primary genre. Camera pushes in on the "Action" cluster. Hover reveals "Hades • 97% • ₹1,200".
5. **Recommendation panel** (2.5s): "Games similar to Elden Ring" → 3 cards slide in with match scores (94%, 89%, 87%). Match score gradient text pulses.

## Outro / punchline
Hard cut to centered logo mark: **"Steam Discovery"** in Russo One, gradient clip. Subtitle: **"10,001 games. One dark neon dashboard."** Deep bell rings out. Fade to black.

## User flow worth showing
Filter games by genre/style/price → Select a game from search → See Game DNA radar + AI description → Get personalized recommendations → Explore PCA similarity map → Analytics dashboard

## Tone
- Preset: `polished`
- Creative direction: gaming analytics showcase — serious product, striking visuals, confident restraint
- Interpretation: Fewer scenes, longer holds. Confidence through restraint. Motion is smooth (200-300ms eases), not snappy. Text holds full reading time. Color palette stays exactly as the app: midnight bg, purple primary, rose accent, glass cards. No generic SaaS language — only real copy from the app.

## Format: landscape — 1920x1080
## Duration: 18 seconds

## Visual identity (from the project)
- Background: `#0F0F23` (linear gradient 135deg #0F0F23 → #1E1C35 → #0F0F23)
- Accent: `#F43F5E` (rose) & `#7C3AED` (purple)
- Text: `#E2E8F0` (foreground), `#94A3B8` (muted)
- Card: `#1E1C35` with border `#4C1D95`
- Display font: **Russo One** (headings, hero, logo)
- Body font: **Chakra Petch** (UI, stats, labels)
- Strongest visual element: Hero banner with neon pulse animation + gradient text clipping; Game DNA radar chart; PCA similarity map scatter

## Share copy (draft)
Built a Steam game discovery dashboard with PCA similarity maps, Game DNA radar charts, and smart recommendations. 10,001 games. One dark neon interface.

## Audio direction
- Role: warm professional bed with sparse, tasteful SFX at key interactions
- Music: `happy-beats-business-moves-vol-12-by-ende-dot-app.mp3` (109.96 BPM, steady/clean)
- Music treatment: Start at 0.0s, volume 0.25. Fade out last 1.5s to 0.05 under outro. No ducking needed (no voice).
- Music cue guidance: Bundled preset available. Strong cues in window: 8.74s, 10.93s, 13.11s, 17.47s, 18.56s, 22.93s. Target locks: Hero lock ~8.74s, Game grid ~13.11s, DNA chart ~17.47s, PCA map ~18.56s, Recommendations ~22.93s (trim to fit 18s window). Beat grid ~0.55s spacing for staggered card entrances.
- Audio-reactive treatment: subtle; use music RMS/bass to make hero banner glow and game card presence breathe. No waveform/equalizer visuals.
- Audio-coupled moments:
  - Scene 1: Hero text types character-by-character with `keyboard/keypress-*` randomized (if typing animation used) or beat-aligned word reveals
  - Scene 2: Sidebar filter clicks → `interface/click_001`
  - Scene 3: 4 game cards stagger in → `casino/card-slide-1` on consecutive beats
  - Scene 4: Radar chart draws → `impact/impactSoft_medium_001` on draw complete
  - Scene 5: PCA dots appear → `casino/chips-stack-1` subtle
  - Scene 6: Recommendation cards → `casino/card-place-1` with match score pulse
  - Outro: Logo slam → `impact/impactBell_heavy_000`
- SFX posture: sparse / moderate; motion-matched; professional restraint. ~7-8 total SFX.
- Restraint rule: No SFX on text that's already reading-heavy. Music stays a bed, never leads.

## Storyboard

### Scene 1 — Hero Hook — 3.0s
Black → hero banner draws: gradient border, neon pulse starts. "Discover Your Next Favorite Game" types out (or word-reveals on beats 0.56, 1.09, 1.64, 2.19). Subtitle fades: "Explore 10,001 games · Smart recommendations · Deep analytics". Four metric chips pop in: "10,001 Games", "Avg 73% Rating", "1,247 Free", "Avg 482 min" — each on beat (2.73, 3.27, 3.82, 4.39).
Sequential/interaction: yes — word-reveal or typing for headline; 4 metric chips sequential on beats
Audio intent: anticipation building, clean and confident
Audio-coupled idea: word-reveal on beats with subtle key ticks or drop sounds; metric chips with card-slide
Music: vol-12 bed at 0.25, fade in 0.5s
Transition mood: clean crossfade (0.4s) → Scene 2

### Scene 2 — Filter Simulation — 3.0s
Sidebar in focus: Genre dropdown opens → "Action" selected (click). Player Style → "Hardcore" (click). Price slider drags 0→5000 (drag sound). Free-to-Play toggle off (switch). Game count updates: "10,001 → 2,847 games". Filtered grid hint appears behind sidebar.
Sequential/interaction: yes — simulated cursor interactions, 4 filter actions sequential
Audio intent: tactile, responsive UI feel
Audio-coupled idea: each filter action gets `interface/click_001` / `interface/switch_001`; count update gets soft `interface/drop_001`
Music: continue bed
Transition mood: hard cut (sidebar slides out, grid slides in) → Scene 3

### Scene 3 — Game Card Grid — 3.5s
4 game cards stagger in (casino/card-slide-1 on beats 6.00, 6.56, 7.09, 7.64): Elden Ring, Hades, Balatro, Cyberpunk 2077. Each shows header img, genre chips, price badge (shimmer anim), rating bar, playtime/positive chips. Card 2 (Hades) hover lift at 9.0s. Free badge on Balatro glows green.
Sequential/interaction: yes — 4 cards stagger on consecutive beats; hover on card 2
Audio intent: satisfying reveal rhythm, then a moment of interactive life
Audio-coupled idea: card-slide on each beat; hover gets `interface/rollover1`
Music: continue
Transition mood: soft crossfade (0.5s) → Scene 4

### Scene 4 — Game DNA Radar — 3.0s
Click Elden Ring → detail view. Radar chart draws axes (Action, Adventure, RPG, Strategy, Multiplayer) then fills polygon animated (0→1 over 1.5s). Tooltip: "Deep, time-sinking adventure • ₹3,279 • 97%". Description text fades in below.
Sequential/interaction: yes — radar draw is sequential (axis by axis or fill sweep)
Audio intent: analytical, revealing depth
Audio-coupled idea: radar axes appear on beats 10.93, 11.46, 12.02, 12.55, 13.11; fill complete gets `impact/impactSoft_medium_001`
Music: continue
Transition mood: dramatic wipe (purple→rose gradient) → Scene 5

### Scene 5 — PCA Similarity Map — 2.5s
Scatter plot fades in: 500+ dots by primary genre color. Camera pushes into Action cluster (zoom + pan over 1.5s). Hover on Hades dot: "Hades • 97% • ₹1,200 • 1,842 min". Dots subtly pulse with music RMS.
Sequential/interaction: yes — camera move is the interaction; hover tooltip
Audio intent: discovery, spatial exploration
Audio-coupled idea: dots appear staggered on beat grid (subtle); hover gets `interface/select_008`; RMS-reactive dot scale/opacity
Music: continue
Transition mood: clean cut → Scene 6

### Scene 6 — Recommendations — 2.0s
"Games similar to Elden Ring" header. 3 rec cards slide in (card-place-1 on beats 17.47, 18.02, 18.56): Dark Souls III (94%), Sekiro (89%), Bloodborne (87%). Match score gradient text pulses once on land.
Sequential/interaction: yes — 3 cards sequential on strong cues
Audio intent: payoff, confidence
Audio-coupled idea: card-place on strong cues; match score pulse gets subtle `impact/impactGlass_light_001`
Music: begin fade out at 17.5s
Transition mood: hard cut to black → Scene 7

### Scene 7 — Outro — 1.0s
Centered: "Steam Discovery" in Russo One, gradient text clip (white→purple→rose). Subtitle: "10,001 games. One dark neon dashboard." Fade to black.
Sequential/interaction: none
Audio intent: finality, brand lock
Audio-coupled idea: logo slam → `impact/impactBell_heavy_000` at 17.47s cue; music ends
Music: faded to 0.05, ends with bell
Transition mood: fade to black

---

**Music mood for this video:** steady, clean, professional (vol-12)
**Audio summary:** Warm mid-tempo bed breathes under the whole edit; sparse SFX mark interactions (clicks, card slides, radar draw, camera move, rec cards); one deep bell locks the hero and outro; subtle RMS reactivity on hero glow and PCA dots makes the dark neon world feel alive without visualizing the audio.