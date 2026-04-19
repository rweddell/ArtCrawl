# ArtCrawl

A desktop slideshow app that fetches and displays images from DeviantArt's public RSS feed.

## Features

- Search DeviantArt by keyword
- Configurable number of images and slide interval
- Safe search toggle
- Fullscreen slideshow with keyboard navigation (← → navigate, Space pause, ESC exit)
- Settings persisted between sessions (`~/.artcrawl/config.json`)
- Images cached locally to reduce repeat downloads

## Requirements

- Python 3.13+
- Dependencies: `customtkinter`, `feedparser`, `requests`, `Pillow`

## Setup

```bash
# Install dependencies (using uv)
uv sync

# Or with pip
pip install customtkinter feedparser requests Pillow
```

## Run

```bash
python main.py
```

## Project Structure

```
ArtCrawl/
├── main.py               # Entry point
├── backend/
│   ├── config.py         # Load/save settings
│   ├── feed.py           # DeviantArt RSS fetching
│   └── image_cache.py    # Download and cache images
└── frontend/
    ├── app.py            # App coordinator + threading
    ├── config_screen.py  # Settings UI
    └── slideshow.py      # Fullscreen slideshow
```
