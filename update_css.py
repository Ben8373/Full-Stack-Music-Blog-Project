from pathlib import Path

css_path = Path("static/css/style.css")
text = css_path.read_text(encoding="utf-8")

start_marker = ".genre-list {"
end_marker = "/* Reviews Section & Cards */"

start_idx = text.find(start_marker)
end_idx = text.find(end_marker)

if start_idx == -1 or end_idx == -1:
    raise SystemExit(f"Markers not found: start={start_idx}, end={end_idx}")

new_genre_css = """.genre-list {
  position: relative;
  display: flex;
  flex-wrap: nowrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.4rem;
  margin-top: 2rem;
  margin-bottom: 1.5rem;
  padding-block: 0.75rem;
  padding-inline: 0;
  width: 100%;
  overflow-x: auto;
  list-style: none;
  border-top: 1px solid rgba(245, 241, 236, 0.35);
  border-bottom: 1px solid rgba(245, 241, 236, 0.35);
}

.genre-list > li {
  display: flex;
  flex: 1 1 0;
  min-width: fit-content;
}

.genre-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: 1 1 0;
  min-width: fit-content;
  padding: 0.25rem 0.6rem;
  border-radius: 0.25rem;
  border: 1px solid rgba(245, 241, 236, 0.72);
  background-color: transparent;
  color: var(--text);
  font-family: var(--font-body);
  font-size: 0.8rem;
  font-weight: 500;
  line-height: 1.2;
  white-space: nowrap;
  text-decoration: none;
  transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
}

.genre-pill:hover,
.genre-pill:focus-visible {
  border-color: var(--text);
  background-color: rgba(245, 241, 236, 0.08);
  color: var(--accent);
}

.genre-pill.is-active,
.genre-pill[aria-current="page"] {
  background-color: var(--accent);
  border-color: var(--accent);
  color: var(--accent-text);
}

/* Circular "All Genres" button: same banner fill + thin orange border */
.genre-list > li:first-child {
  flex: 0 0 auto;
}

.genre-list > li:first-child .genre-pill,
.genre-list > .genre-pill:first-child,
.genre-list > li:first-child .genre-pill.is-active,
.genre-list > li:first-child .genre-pill[aria-current="page"],
.genre-list > .genre-pill:first-child.is-active,
.genre-list > .genre-pill:first-child[aria-current="page"] {
  flex: 0 0 auto;
  width: 3.1rem;
  height: 3.1rem;
  padding: 0.25rem;
  border-radius: 50%;
  background-color: transparent;
  border: 1px solid var(--accent);
  color: var(--accent);
  white-space: normal;
  line-height: 1.05;
  font-size: 0.72rem;
  text-align: center;
}

"""

css_path.write_text(text[:start_idx] + new_genre_css + text[end_idx:], encoding="utf-8")
print("Updated static/css/style.css cleanly.")