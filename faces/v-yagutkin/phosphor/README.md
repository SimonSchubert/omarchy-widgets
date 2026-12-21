# PHOSPHOR

A full-screen Omalauncher Face for OWL 31 and later (launcher 1.20.0 or newer). The five tabs share a single home page. Red Shift follows two cats in an industrial desert. Blue Hour shows the snowy Midnight District. Changing Palette switches all five illustrations and their animation layers together. A chosen HOME photo stays in place until you restore the built-in scene.

## Install

For a new installation, copy `face.owl` to `~/.config/omalauncher/widgets/phosphor.owl`. When updating an existing installation, overwrite the installed Face under its existing filename. Oma associates saved preferences, tasks and photos with that filename. The launcher places a new installation on a free Face page to the left of the tile pages. Swipe between home pages as usual. Move the Face in Settings → Pages. Swipe up for the configured drawer. The Face leaves the status area, camera cutout and bottom gesture area to the launcher. It uses the keyboard inset for search and entry fields.

## Controls

Tap the PHOSPHOR header or open SYS → PHOSPHOR settings. Choose a palette, pick a still photo for the HOME scene, restore the current theme’s illustration, hide cats, pause ambient motion, move the sidebar or use the arrows to reorder tabs. Android keeps a widget-specific copy of a picked photo. A still photo saves power. Animated images can play independently of the cat motion setting.

* **HOME** shows local time, weather, battery and four to eight favorite slots. Tap an icon to open the app. An empty slot has a plus sign.
* **APPS** shares its favorites with HOME. Tap the PHOSPHOR header and use App layout in settings to switch between Grid and List. Grid is the default. The layout is saved and applies to search results too. Drag on the letter strip to filter and choose the asterisk to reset. Search matches the drawer and Enter opens the first result. On compact screens search takes priority over the index and shortcuts.
* **INBOX** groups active notifications by Android package. Tap a group heading to expand or collapse it. PHOSPHOR remembers that choice for each package.
* **LOG** shows two rolling weeks. Select a day, tap Task to switch to Note or back, type and tap +. Tap a task to toggle completion. Tap × then Delete to remove an entry. Earlier entries keeps past dates accessible. Saving is local, with up to 200 entries of 500 characters each. Upcoming events cover the full calendar feed, independent of the selected task date. Tap an event to open it in Android.
* **SYS** reports battery, storage, RAM, Wi-Fi and Bluetooth state. Traffic totals count bytes since boot when the device supplies them. Radio status describes whether the radio is enabled. Taps open supported Android settings.

## Notifications

Oma provides up to 50 recent active notifications, excluding ongoing items. Each header shows the app icon and name, the total in that feed after local hiding, and the unread count. Notifications from the same package share a group across profiles. A pixel envelope appears when the launcher has no app icon. Groups are ordered by the newest notification matching the current filter, with the newest first inside each group. Empty groups disappear automatically.

* **All** shows every visible item. **Unread** shows only those unseen in PHOSPHOR. Opening an item or tapping **Read all** marks it locally. Android does not provide read receipts. Read all does not dismiss notifications.
* **Dismiss** asks Android to remove that notification from the system shade. PHOSPHOR follows the live feed, so an item that Android keeps remains visible.
* **Clear Group** appears in an expanded group with dismissible items. It shows the application and count for confirmation. Choose **Dismiss** to remove those items from Android or **Cancel** to keep them. Unread mode leaves read items alone. The action excludes protected, locally hidden, newly arrived and changed items. There is no system undo.
* **Hide here** hides a protected notification only inside PHOSPHOR. **Restore** brings back all locally hidden items still in the feed. Neither action changes Android notifications.

## Favorites

Tap the PHOSPHOR header to open settings. **Favorite slots** adjusts the number of positions from 4 to 8. The row wraps when space is limited. Lowering the count hides extra manual positions, so increasing it again restores them. **Monochrome icons** uses the current theme's ink color. Turn it off to use the icons provided by the drawer. Some apps supply only a monochrome icon or no icon. A small pixel grid marks a missing icon.

* **Add** by tapping an empty slot, then choosing an app from the grid or list. Hold a grid icon or tap a list star to pin an app. This fills the first empty position. When all slots are full, tap the position you want to replace.
* **Replace** by holding a favorite on HOME or APPS and choosing a different app from the grid or list. Search is available while choosing.
* **Swap** by holding a favorite and tapping another position. Selecting an already pinned app also exchanges their positions.
* **Remove** by holding a pinned grid icon, tapping a filled star or holding the icon and tapping Remove. Cancel exits selection without changing the slots.
* **Use frequent apps** resets manual choices and follows drawer ranking. The first edit saves the displayed order.

## Privacy and performance

The only external request is a GET to `https://wttr.in/?format=j1` every 30 minutes for IP-based weather. The weather provider sees the connection IP. No device location, notification content, app list, notes, calendar data or photo is sent. Weather may be unavailable or reflect the network exit location. Notification and calendar access are optional. PHOSPHOR saves collapsed package identifiers and local read and hide markers derived from notification keys and timestamps. Notification text is not saved in these preferences. Treat the home screen as visible to anyone looking at the device.

The clock, memory, storage and traffic update once per minute. Android pushes battery, app and notification changes. The illustration fits within the scene with its original proportions. Margins depend on available space. With Cats off, only the upper skyline is shown. Both themes pause their effects off screen, with Motion disabled or in battery saver.

**Red Shift** uses drifting dust, chimney smoke and occasional ear and tail movements on HOME. APPS adds a blink and an ear twitch. INBOX animates the terminal waveform and status lights. LOG adds breathing and brief changes in lamp brightness. SYS cycles generator lights and animates a sleeping cat. Custom photos get a dust overlay. With Cats on, the toolbox appears along the bottom of the photo as a companion.

**Blue Hour** on HOME overlays drifting snow, an occasional shooting star, steam, brief window flickers, movement at the ledge cat’s tail tip and a small breathing and blinking cycle on the sleeping cat. The cat facing away has no visible eyes. The source image remains still. The scene runs at up to six frames per second. The four compact illustrations run at up to five frames per second. APPS adds blinking and snow. INBOX animates the cat’s eyes, radio and snow behind the window. LOG has slow breathing, dust and soft lamplight. SYS shows steam, cycling indicators and a fading sleep symbol. A custom wallpaper gets a light snowfall and, with Cats enabled, the APPS companion. All effects use separate drawing layers and keep the artwork at its original proportions. Each illustration occupies its own space outside the interactive controls. Motion off and battery saver suspend these effects. Oma stops the animation clock when the Face leaves the screen. No shell commands, packages, external fonts or downloaded artwork are required.

## Attribution and licensing

**Red Shift artwork** is included under the MIT license below, to the extent copyright applies. The project owner supplied the generated artwork and authorized its inclusion. The five illustrations are extracted directly from that sheet and encoded as local WebP assets. Only the outer background of the four compact illustrations is removed. The original colors and proportions are preserved.

| Tab | Illustration | Embedded asset |
| --- | --- | --- |
| HOME | Two cats above an industrial desert | desert |
| APPS | Cat in a toolbox | toolbox |
| INBOX | Cat and analog communication terminal | receiver |
| LOG | Sleeping cat on engineering blueprints | blueprint |
| SYS | Two cats beside a generator | generator |

**Midnight District** is an AI-generated illustration supplied by the project owner and released under the MIT license below with their explicit permission, to the extent copyright applies. The full 1122 × 1402 illustration is embedded as WebP. To meet the Store file limit, color levels were quantized before lossless WebP encoding. The maximum measured change is 1 in 255 per RGB channel. No interface elements are part of the illustration.

**Blue Hour page illustrations** are generated artwork supplied by the project owner and included under the MIT license below, to the extent copyright applies. The four transparent WebP assets follow the supplied sheet from top to bottom. APPS shows a cat above illuminated pipes, INBOX a cat and radio, LOG a cat reading by lamplight and SYS a sleeping cat beside a generator. The outer background was removed to let the interface palette show through. The images are embedded in face.owl as pipesArt, radioArt, deskArt and motorArt. No sidecar files are required.

The original OWL code, animation overlays, bitmap clock and title glyphs, pixel icons, documentation and previews are licensed under MIT. Store previews show empty favorite slots to avoid sharing personal app choices.

Body text uses the launcher's own font. Installed app and notification icons and user photos are runtime content under their respective owners' licenses. No third-party font files, app logos or photos are distributed.

## MIT License

Copyright (c) 2026 PHOSPHOR contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
