# группы (desktop groups)

Desktop groups on the home screen: each group keeps its own layout of widgets, apps and folders, while the wallpaper and theme stay the same.

The tile shows the groups and a `+` button. Tap a group to switch the home screen to its layout; tap empty space on the tile or `+` to open the screen for creating groups and for removing widgets from or adding widgets back to the current group.

## How it works

- Groups are copies of `~/.config/omalauncher/home/layout.toml` kept in `~/.config/omalauncher/home/groups/<name>.toml`; `~/.cache/omalauncher-groups.active` remembers the current group. Group names are restricted to 1-60 characters, no `/` or `\`, and not starting with a dot.
- Switching groups copies the current `home/layout.toml` into the active group's file and writes the target group's layout to `home/layout.toml`. Removing a widget from the current group or adding one back edits only the current `home/layout.toml` (and its group file). **Files in `~/.config/omalauncher/widgets/` are never changed, moved or replaced**, so the launcher's persisted `state ... persist` values stay with each widget file, whether a widget is shown in one group, many groups, or none. Deleting a group only removes its layout file; the widgets themselves stay in `widgets/` untouched.
- The "remove" list shows widgets present in the current layout; the "add" list shows the other home-screen widget files found in `widgets/` (`widget "..."` files, excluding the groups widget itself, faces, apps, panels, keybars, strips and wallpapers). Adding a widget places it at its saved cell from the group layouts when free, otherwise at the first free spot.
- The Python helper is bundled inside `widget.owl` and written by the widget itself to `~/.cache/owl-groups/desktop-groups.py` (updated when the embedded copy changes). It uses only the Python standard library and makes no network requests. The widget runs it with `python3`.
- Files it writes: `~/.config/omalauncher/home/groups/` (group layouts), `~/.config/omalauncher/home/layout.toml` (when switching, adding or removing), and `~/.cache/omalauncher-groups.{json,active,request,lock}`.

Needs Linux. Packages: `python` (declared in `requires`).
