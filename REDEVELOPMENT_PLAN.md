# Steam Game Discovery System — Premium Redesign Plan

> Status: **Plan only — awaiting approval.** No files have been modified.
> Design direction sourced from the `ui-ux-pro-max` skill (gaming product profile).

---

## 1. Design Direction (from ui-ux-pro-max)

### 1.1 Product profile
- **Product type**: Gaming entertainment platform (searchable catalog + analytics)
- **Primary style**: 3D & Hyperrealism (immersive gaming aesthetic) — dark-first
- **Secondary styles**: Cyberpunk UI accents (neon glow, HUD feel), Bento Box Grid for dashboard tiles, Data-Dense Dashboard for analytics
- **Landing pattern**: Feature-Rich Showcase (hero → feature grid → curated collections → analytics → compare → CTA/footer)
- **Mode support**: Dark (default) + Light (full parity, independently tested)

### 1.2 Color tokens (semantic)
Source: Gaming palette — neon purple + rose action, deep dark background.

| Token | Hex | Usage |
|-------|-----|-------|
| `--color-primary` | `#7C3AED` | Primary actions, brand accent |
| `--color-on-primary` | `#FFFFFF` | Text on primary |
| `--color-secondary` | `#A78BFA` | Secondary highlight, links |
| `--color-accent` | `#F43F5E` | CTA, "Trending" badge, match score emphasis |
| `--color-background` | `#0F0F23` | App canvas |
| `--color-surface` | `#1E1C35` | Cards, panels |
| `--color-muted` | `#27273B` | Muted surfaces, inputs |
| `--color-muted-foreground` | `#94A3B8` | Secondary text, labels |
| `--color-foreground` | `#E2E8F0` | Primary text |
| `--color-border` | `#4C1D95` | Dividers, borders |
| `--color-destructive` | `#EF4444` | Errors |
| `--color-success` | `#34D399` | Good ratings, free badge |
| `--color-warning` | `#FBBF24` | Mid ratings |
| `--color-danger` | `#F87171` | Low ratings |

Light mode: full token remap (not inverted) — white/near-white surfaces, slate text, brand purple retained. Tested independently.

### 1.3 Typography
- **Display / headings**: `Russo One` (impact, gaming)
- **Body / UI**: `Chakra Petch` (techy, readable)
- **Data / numbers**: tabular figures via `font-variant-numeric: tabular-nums`
- **Scale**: 12 / 14 / 16 / 18 / 24 / 32 / 48
- **Line height**: 1.5–1.75 body; 1.1–1.2 display
- **Import**: Google Fonts with `font-display: swap`

### 1.4 Iconography
- Replace all emoji structural icons with **Lucide** SVG icons (uniform 1.5px stroke, consistent sizing tokens: 16 / 20 / 24px)
- Decorative icons beside visible text → `aria-hidden="true"`
- Standalone icon buttons → accessible label + state

### 1.5 Motion
- Micro-interactions: 150–250ms, `ease-out` (enter) / `ease-in` (exit, ~60% of enter)
- Staggered grid entrance: 30–50ms per item
- Hover: `translateY(-3px)` + shadow, `transform` only (no layout thrash)
- `prefers-reduced-motion`: disable non-essential animations
- No animation blocks input; all interruptible

### 1.6 Accessibility baseline
- Contrast ≥ 4.5:1 normal text (7:1 where easy), 3:1 large text
- Focus rings: 2–3px, `--color-ring`
- Keyboard nav order matches visual order; skip-to-content
- ARIA labels on icon buttons; `aria-live` for toasts
- No color-only meaning (icons/text accompany color)
- Touch targets ≥ 44×44px (web: ≥ 24px pointer, but aim for 44px)

---

## 2. Current Architecture Assessment

### 2.1 What works (preserve)
- Data loading + caching (`@st.cache_data`), `lru_cache` image validation
- Filter pipeline (`apply_filters`) — genre, player style, price, ratings, free-only, sort
- Recommendation engine (genre/rating/price weighted)
- Popular / Trending / Hidden Gems logic
- PCA similarity map, Game DNA radar
- Compare-two-games flow
- Analytics charts
- CSV export

### 2.2 Issues to fix
1. **USD→INR conversion not applied** — `USD_TO_INR = 82` constant defined but `price_inr = price.round(2)` uses raw USD value. Fix: `price_inr = (price * USD_TO_INR).round(2)`.
2. **`compute_pca_map` cached but never used** — PCA recomputed inline; cache invalidation risk. Either use cached version or remove dead code.
3. **`steam.csv` has 94 rows** — README implies large dataset; verify data integrity / plan for real Steam dataset import.
4. **No error handling** around image fetch, malformed rows (`on_bad_lines="skip"` silently drops), empty filtered state.
5. **Monolithic `app.py`** (~1494 lines) — hard to maintain; split into modules.
6. **Theme toggle is CSS-only via `prefers-color-scheme`** — no in-app toggle; add explicit light/dark toggle persisted in session state.
7. **No loading skeletons**, no empty-state guidance, no "no results" suggestions.
8. **Search is a selectbox** — replace with debounced text input + autocomplete dropdown (per UX guideline).
9. **No validation** of `appid` for image URL; many placeholders.
10. **No tests** at all.

### 2.3 Bugs / latent risks
- `get_game_image` makes a network HEAD request per card render (cached, but cold cache = slow first load). Consider lazy loading + placeholder-first.
- `compute_recommendations` iterates all rows in Python (O(n²)); fine for 94 rows, problematic for 10k+.
- `filtered_df["price_inr"].max()` can be 0 → `max_price_inr = 1` edge case handled, but slider range weird.
- Duplicate appids not deduped (only by name).
- `average_playtime` quantile thresholds computed on filtered subset (inconsistent UX).

---

## 3. Proposed Architecture

```
Steam-Game-Discovery-System/
├── app.py                      # entrypoint: page config, routing, session state
├── config.py                   # constants (USD_TO_INR, theme tokens, paths)
├── data/
│   ├── loader.py               # load_data, caching, validation
│   ├── filters.py              # apply_filters
│   └── recommend.py            # compute_recommendations, popular/trending/gems
├── ui/
│   ├── theme.py                # CSS injection (dark/light), tokens
│   ├── components/
│   │   ├── game_card.py
│   │   ├── rec_card.py
│   │   ├── metric_card.py
│   │   ├── search_bar.py
│   │   └── empty_state.py
│   ├── sections/
│   │   ├── hero.py
│   │   ├── game_detail.py
│   │   ├── browser_tabs.py
│   │   ├── compare.py
│   │   ├── similarity_map.py
│   │   └── analytics.py
│   └── charts.py               # plotly wrappers with consistent styling
├── utils/
│   ├── image.py                # get_game_image, validate_image_url
│   ├── pca.py                  # cached PCA computation
│   └── description.py          # generate_description
├── tests/
│   ├── test_filters.py
│   ├── test_recommend.py
│   ├── test_data_loader.py
│   └── test_description.py
├── design-system/              # generated by ui-ux-pro-max (MASTER.md)
├── .streamlit/config.toml
├── requirements.txt
├── pyproject.toml
└── README.md
```

Keep Streamlit single-page (no multi-page app) to preserve current UX; use anchor sections + sidebar nav.

---

## 4. UI/UX Redesign Plan

### 4.1 Global shell
- **Top hero banner** (value prop + live stats) — sticky mini-header on scroll
- **Sidebar** (filters) with collapsible groups, clear section labels, live game count
- **Theme toggle** (sun/moon icon, top-right) persisted in `st.session_state` + `localStorage` via JS
- **Skip-to-content** link
- **Footer** with credits + export

### 4.2 Game card (premium)
- Steam header image (16:9, lazy, placeholder-first with shimmer)
- Title (Russo One, truncated with tooltip)
- Genre chips (max 3 + "+N")
- Price badge (gradient; FREE in green)
- Rating bar with color + numeric (not color-only)
- Playtime + positive count chips
- Hover: lift + glow border + "Recommend similar" button reveal
- Keyboard focus ring

### 4.3 Discovery sections
- **Hero**: "Discover Your Next Favorite Game" + animated stat counters
- **Quick filters row**: genre pills (horizontal scroll on mobile), player-style toggle
- **Curated tabs**: Popular / Trending / Hidden Gems — each with empty state + "broaden filters" CTA
- **Recommendations panel**: slide-in card list with match score, explanation tooltip ("Matched on: genre overlap 42%, rating 30%, price 20%")
- **Game detail**: 3-column (image / description+rating / DNA) → collapses to stacked on mobile
- **Compare**: side-by-side with winner highlighting (green check), DNA overlay
- **Similarity map**: interactive scatter with genre color legend, zoom, hover card
- **Analytics**: bento grid of charts (price, rating, scatter, genre, playtime) with consistent theming

### 4.4 Empty & error states
- No results → "No games match. Try widening price range or lowering min ratings." + reset button
- Image load fail → placeholder with game initials
- Data load fail → error card with retry
- Recommendation empty → suggest alternative game

### 4.5 Responsive
- Breakpoints: 375 / 768 / 1024 / 1440
- Mobile: 1 col cards, sidebar becomes drawer, charts stack, tabs scroll
- No horizontal scroll; touch targets ≥ 44px

---

## 5. Performance Plan
- Cache data load (already) — keep
- **Lazy image loading**: placeholder first, fetch Steam header only when in viewport (IntersectionObserver via `st.components.v1.html` or accept Streamlit's native lazy)
- Debounce search input (300ms)
- Vectorize recommendation scoring (numpy) for scale
- Memoize PCA; use cached function actually (fix dead code)
- Reduce network HEAD requests: cache image existence in session; fall back to placeholder on first failure without retry storm
- Virtualize raw-data table (Streamlit's `st.dataframe` already virtualizes)
- `st.cache_data` TTL for image validation cache

---

## 6. Code Quality Plan
- **Modularize** per architecture (§3)
- **Type hints** + docstrings on public functions
- **Config centralization** (`config.py`)
- **Constants** for magic numbers (quantile thresholds, n=12, etc.)
- **Error handling**: try/except around image fetch, CSV parse; surface user-friendly messages
- **Logging** (Python `logging`) for debug; no print
- **Linting**: add `ruff` + `black` config in `pyproject.toml`
- **Tests**: pytest for filters, recommendations, loader, description (target ≥ 70% coverage of logic)
- **CI**: GitHub Actions (lint + test) — optional, propose later

---

## 7. Bug Fixes (concrete)
1. Apply `USD_TO_INR` in `load_data`
2. Dedupe by `(appid, name)` keeping highest rating
3. Compute quantile thresholds on full dataset, not filtered subset (or document)
4. Guard empty `filtered_df` in all chart functions
5. Fix `compute_pca_map` usage or remove
6. Add input validation for `price_range` (min ≤ max)
7. Handle missing `appid` / invalid image gracefully
8. Add `st.set_page_config` only once (already OK)

---

## 8. Implementation Phases

| Phase | Scope | Deliverable |
|-------|-------|-------------|
| **P1** | Foundation | Modularize codebase; fix bugs (§7); add tests; `config.py` |
| **P2** | Design system | Theme tokens, CSS, typography, icon swap; light/dark toggle |
| **P3** | Components | Game card, search bar, metric card, empty state, rec card |
| **P4** | Sections | Hero, detail, browser tabs, recommendations panel |
| **P5** | Advanced | Compare, similarity map, analytics bento grid |
| **P6** | Performance | Lazy images, debounced search, vectorized scoring, PCA cache |
| **P7** | Polish & QA | Accessibility audit, responsive test, reduced-motion, pre-delivery checklist |
| **P8** | Docs | README update, CHANGELOG, run instructions |

Each phase ends with a runnable app + tests green before next phase.

---

## 9. Quality Gates (must pass before "done")
- [ ] No emoji as structural icons
- [ ] All interactive elements have hover + focus + pressed states
- [ ] Contrast verified in both themes (tool-checked)
- [ ] Reduced-motion respected
- [ ] Responsive at 375/768/1024/1440
- [ ] No horizontal scroll on mobile
- [ ] All buttons functional (no fake interactions)
- [ ] No mock data presented as real
- [ ] Empty states + error states present
- [ ] Tests pass; lint clean
- [ ] README accurate

---

## 10. Open Questions for You
1. **Dataset**: Keep 94-row sample or import a real Steam dataset (e.g., 10k+ rows)? Larger data needs vectorized scoring + pagination.
2. **Charts library**: Stay with Plotly (current) or add Altair for richer interactivity?
3. **Deployment target**: Local only, or Streamlit Cloud / Docker? (affects image caching, secrets)
4. **Theme default**: Dark (recommended for gaming) — confirm?
5. **Scope of Phase 1**: Full modularization first, or keep single file and refactor incrementally?

---

## 11. Estimated Effort
- P1–P2: ~2 days
- P3–P5: ~3–4 days
- P6–P8: ~2 days
- **Total**: ~7–9 days of focused work, delivered in reviewable phases.

---

*Prepared with design intelligence from ui-ux-pro-max (gaming product profile: 3D & Hyperrealism, neon purple+rose, Russo One / Chakra Petch).*
