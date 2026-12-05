# Hyperframes Composition Brief: Steam Game Discovery System

## Objective
Create a short launch-style brag video for Steam Game Discovery System.

## Output
- Composition directory: `brag-output/composition/`
- Rendered video: `brag-output/brag.mp4`
- Format: landscape — 1920x1080
- Duration: 18 seconds

## Source Material
- Project root: `C:\Users\Pradeep Yedage\Desktop\PROJECTS\Steam-Game-Discovery-System`
- Primary files read: `app.py`, `config.py`, `design-system/steam-discovery/MASTER.md`, `README.md`, `utils/description.py`, `data/recommend.py`, `utils/pca.py`
- Product name: Steam Game Discovery System
- Tagline / strongest claim: "Discover Your Next Favorite Game" / "Explore 10,001 games · Smart recommendations · Deep analytics"
- Key UI or visual moment to recreate: Hero banner with neon pulse + gradient text, Game DNA radar chart, PCA similarity map scatter, Game card grid with shimmer price badges
- Copy that must appear verbatim:
  - "Discover Your Next Favorite Game"
  - "Explore 10,001 games · Smart recommendations · Deep analytics"
  - "10,001 Games" / "Avg 73% Rating" / "1,247 Free" / "Avg 482 min"
  - "Games similar to Elden Ring"
  - "Deep, time-sinking adventure"
  - "Steam Discovery"
  - "10,001 games. One dark neon dashboard."

## Creative Direction
- Tone preset: `polished`
- Creative direction: gaming analytics showcase — serious product, striking visuals, confident restraint
- Interpretation: Fewer scenes, longer holds. Confidence through restraint. Motion is smooth (200-300ms eases), not snappy. Text holds full reading time. Color palette stays exactly as the app: midnight bg, purple primary, rose accent, glass cards. No generic SaaS language — only real copy from the app.
- Angle: A dark neon gaming analytics showcase — serious product, striking visuals. The hook is the interface itself: a midnight purple/rose gradient world where every card glows, every chart breathes, and the similarity map reveals hidden connections between games.
- Hook: Black screen → single pulsing neon line draws the hero banner: "Discover Your Next Favorite Game" in Russo One, gradient text clipping from white → purple → rose. The stat chips snap in one by one on beat.
- Outro / punchline: Hard cut to centered logo mark: "Steam Discovery" in Russo One, gradient clip. Subtitle: "10,001 games. One dark neon dashboard." Deep bell rings out. Fade to black.
- Avoid:
  - Generic SaaS language
  - Abstract filler visuals
  - Unrelated visual redesign

## Visual Identity
- Background: `#0F0F23` (linear gradient 135deg #0F0F23 → #1E1C35 → #0F0F23)
- Text: `#E2E8F0` (foreground), `#94A3B8` (muted)
- Accent: `#F43F5E` (rose) & `#7C3AED` (purple)
- Display font: **Russo One** (headings, hero, logo)
- Body font: **Chakra Petch** (UI, stats, labels)
- Visual references from the project: Hero banner with neon pulse animation + gradient text clipping; Game DNA radar chart (Plotly polar); PCA similarity map scatter (Plotly); Game card with header image, genre chips, shimmer price badge, rating bar, stat chips

## Storyboard
Use the storyboard in `brag-output/brag-plan.md` as the creative contract.

Scene summary:
1. **Hero Hook** — 3.0s — Hero banner draws, headline types/reveals, 4 metric chips pop in on beats
2. **Filter Simulation** — 3.0s — Sidebar filter interactions (genre, player style, price, free toggle), count updates
3. **Game Card Grid** — 3.5s — 4 game cards stagger in, hover on card 2
4. **Game DNA Radar** — 3.0s — Radar chart axes draw + fill sweep, description fades
5. **PCA Similarity Map** — 2.5s — Scatter plot fades in, camera pushes into Action cluster, hover tooltip
6. **Recommendations** — 2.0s — 3 rec cards slide in with match scores on strong cues
7. **Outro** — 1.0s — Logo + subtitle, deep bell, fade to black

## Audio
- Audio role: warm professional bed with sparse, tasteful SFX at key interactions
- Audio arc: Steady bed throughout; SFX punctuate interactions; deep bell bookends hero and outro; RMS reactivity on hero glow and PCA dots adds life
- Music: `happy-beats-business-moves-vol-12-by-ende-dot-app.mp3`
- Music treatment: Start at 0.0s, volume 0.25. Fade in 0.5s. Fade out last 1.5s (from ~16.5s) to 0.05 under outro. No ducking needed.
- Music cue guidance: Bundled preset at `<skill-dir>/assets/music/cues/happy-beats-business-moves-vol-12-by-ende-dot-app.music-cues.json`. Strong cues in window: 8.74s, 10.93s, 13.11s, 17.47s, 18.56s, 22.93s. Target locks (adjusted for 18s window): Hero lock ~8.74s (scene 1 end), Game grid ~13.11s (scene 3 cards), DNA chart ~17.47s (scene 4 fill complete), Recommendations ~17.47/18.02/18.56s (scene 6 cards on consecutive strong cues). Beat grid ~0.55s spacing for staggered entrances.
- Audio-reactive treatment: subtle; use music RMS/bass to make hero banner glow and game card presence breathe. No waveform/equalizer visuals.
- Audio-coupled moments:
  - Scene 1: Hero text word-reveal on beats with subtle key ticks or drop sounds; metric chips with card-slide
  - Scene 2: Filter clicks → `interface/click_001` / `interface/switch_001`; count update → `interface/drop_001`
  - Scene 3: 4 game cards stagger → `casino/card-slide-1` on consecutive beats; hover → `interface/rollover1`
  - Scene 4: Radar axes appear on beats; fill complete → `impact/impactSoft_medium_001`
  - Scene 5: Dots appear staggered (subtle); hover → `interface/select_008`; RMS-reactive dot scale/opacity
  - Scene 6: 3 rec cards → `casino/card-place-1` on strong cues; match score pulse → `impact/impactGlass_light_001`
  - Scene 7: Logo slam → `impact/impactBell_heavy_000`
- SFX selection guidance: Sparse, motion-matched, professional restraint. ~7-8 total SFX. Prefer low HF-risk files: `interface/click_001`, `interface/switch_001`, `interface/drop_001`, `casino/card-slide-1`, `casino/card-place-1`, `interface/rollover1`, `interface/select_008`, `impact/impactSoft_medium_001`, `impact/impactGlass_light_001`, `impact/impactBell_heavy_000`.
- SFX analysis guidance: `<skill-dir>/assets/sfx/sfx-analysis.md` — prefer low/medium HF risk for polished moments
- Exact SFX choice: Hyperframes should choose filenames, timestamps, density, and volume based on the implemented animation.
- Audio files: copy the chosen music and any Hyperframes-selected SFX into `brag-output/composition/assets/`

## Hyperframes Instructions
Load the composition-building Hyperframes skills — `hyperframes` (composition contract + `data-*` timing, `references/format.md`; motion, eases and seek-safe keyframes in `references/motion.md`; look in `references/look.md`), `hyperframes-registry` (ready-made effects, transitions, titles), `media-use` (music, SFX, audio-reactive data), and `hyperframes-cli` (lint/check/render). /brag is its own workflow: skip the `hyperframes` storyline step: don't read `references/types/*` or `references/story.md`, don't propose storylines, and don't write a `SPEC.md`. The brag plan and composition brief replace them, including the LOOK line `references/look.md` asks for. Also skip its `usage`, `history`, `feedback` and REVIEW.md steps; `check` is brag's gate. Do not route into its generic launch-video workflow. Prefer native Hyperframes conventions over anything in `/brag`.

Requirements:
- Show at least one real UI, copy, or visual element from the source project.
- Keep all text readable in the final render.
- Keep the video within 18 seconds.
- Include the planned music/SFX layer.
- Treat `/brag` audio notes as guidance, not a fixed cue sheet. Choose SFX after the visual animation exists.
- Treat music cue metadata as optional timing hints. Hyperframes decides exact animation timing and should ignore cues that hurt readability, scene pacing, or the product story.
- Major reveals may move toward nearby strong cues within about 0.15s. Smaller entrances may align to nearby beat points within about 0.10s. Use only 1-3 strong cue locks in a 18s video unless the edit clearly benefits from more.
- Use SFX to support motion and interaction: card sounds for card-like reveals, short announcement cues for major payoffs, key/click sounds for text or user actions, and restraint when the edit is already busy.
- Honor planned music treatment such as fade-outs, ducking, beat-aligned reveals, or letting a final SFX ring over the music, using the best Hyperframes-supported implementation.
- When music is present and the treatment is not `none`, consider Hyperframes audio-reactive workflow: extract audio data and use RMS/frequency bands for subtle, brand-specific motion. Good targets are glow, depth, background warmth, card presence, title emphasis, or other existing visual elements. Avoid waveform/equalizer visuals, musical-note graphics, generic particle systems, strobing, or heavy pulsing.
- Use local assets for audio and any required runtime/media dependencies when possible.
- Run `hyperframes check` before render — it is brag's single gate.
- Keep creation and rendering local. Remote or publishing workflows require a separate explicit user request.