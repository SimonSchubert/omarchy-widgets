# TOP FOLDER

A highly customizable app folder for the home screen. The tile arranges its mini app icons evenly to the edges for any widget shape, and tapping the tile opens a compact 5-column app window. The gear button in that window opens the full-screen view with all settings.

- Custom grid from 1 to 10 columns by 1 to 10 rows, with pages and drag-and-drop ordering in **Layout**.
- Icon colors: full color, monochrome (old-newspaper style), theme, white, black and black-and-white.
- Icon shapes: square, circle, rounded, theme, parallelogram, triangle, blinds, wide cross, spiral, star, hash and currency (`$`, `₽`, `€`, `¥` depending on the widget language).
- Folder theme: background, frame or transparent; background and border colors including a custom hex value.
- Title fonts, icon size slider (70–100%) and optional folder name under the tile.
- Tapping the tile opens the compact 5-column window; with 1×1 grid, tapping opens the single app directly.
- “Add folder to Home screen” creates another TOP FOLDER widget with the same style and settings, but an empty app list and the default name `######`.
- Six interface languages: English (default), Russian, German, French, Japanese and Chinese.

The widget has no external package requirements. Its only helper command is the launcher's `owl-send`, used when creating another folder widget.

## Credits

Parts of the folder tile and its pages build on [`tlubowe/home-folder`](../../tlubowe/home-folder) (MIT).
