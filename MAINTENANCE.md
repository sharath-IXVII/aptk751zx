# Maintenance

- **Is it working?** Actions → Health check: green means the YouTube and Instagram logins work.
- **`invalid_grant` or YouTube 401:** run `python tools/get_youtube_token.py client_secret.json` and update the secret `YT_REFRESH_TOKEN`.
- **Build an episode:** Actions → Ramayana episode → Run workflow. It uploads private.
- **Library versions are pinned** in `ramayana/requirements.txt`. An unpinned update broke the voice in December 2026.
