# @titaned/tels-brand-openedx

TitanEd brand package for Open edX Ulmo.

**Start here:** [CONTROLS.md](./CONTROLS.md) — which file to edit for each UI class.

Branch: `sonu-change-native-tels-brand-openedx` (do not put feature work on `master`).

```bash
npm install
make build
npm run sync-dark-tokens   # after adding a light token: gives it a dark twin (make build checks this)
npm run serve     # dist/ + values saved or previewed on the preview page, for Tutor brandOverride (port 3000)
npm run preview   # Themes (create / use theme templates, font upload) + global + component token cards with Edit (Preview in apps / Save) + History/Revert + Download/Import, translatable, RTL: http://127.0.0.1:8765/light.html and /dark.html
```

Every pull request is checked, whatever branch it goes to (`.github/workflows/pr-checks.yml`): the build, the tokens,
contrast, and whether `dist/` is what the build makes. Pictures of the preview before and after are in the report
"pictures" of the run. A problem a pull request adds rejects it; what was there before is only listed. How to run the
checks on your own computer: the README of [TitanEd/.github](https://github.com/TitanEd/.github).

| Folder | Purpose |
|--------|---------|
| `paragon/tokens/src/core/global/` | Radius, spacing, typography (Phase 1 shared) |
| `paragon/tokens/src/core/components/container/` | Main max-width (all MFEs) |
| `paragon/tokens/src/themes/light/global/` | Primary + brand kit |
| `paragon/tokens/src/themes/light/components/` | Button / Link / Text / Tabs / Form / Dropdown |
| `paragon/overrides/` | Component bridges (layout, forms, selects, searchfield, buttons, tinymce) |
| `paragon/_*.scss` | Per-MFE + header/footer maps (`_catalog`, `_learning`, …) |
