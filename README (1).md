# Data

We do **not** redistribute the images and videos (third-party licenses). This folder lists what we used so the dataset can be rebuilt.

| File | What it contains | Where to get it |
|---|---|---|
| `split_4classes.csv` | Every image's file name, true label, and whether it is in the tuning (`dev`) or `test` split | Drive: `baby_monitor/experiments_complete/20261210_075451/split_4classes.csv` |
| `image_sources.csv` | `file,label,source_url,license` for each of the 87 photos | Fill in by hand (Pexels / TikTok / YouTube links) |
| `video_sources.csv` | `file,label,source_url,license` for each of the 56 clips | Fill in by hand (mostly Pexels) |

## Folder layout expected by the notebook (in Google Drive)
```
baby_monitor/
  data/
    sleeping/  awake/  playing/  crying/     # images (87 total)
    Videos/
      Sleeping/  Awake/  playing/  Crying/   # clips (56 total)
```

## Audio
ESC-50 is downloaded automatically by the notebook from https://github.com/karolpiczak/ESC-50 (folds 1-2 tuning, 3-5 test).
