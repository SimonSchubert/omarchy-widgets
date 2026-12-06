# Local widgets

Browse, preview, restore, and serve your Omalauncher home-screen widgets.

## Restore a removed widget

Omalauncher moves removed widget files into `~/.config/omalauncher/widgets/.removed/` instead of deleting them. Select one in the app to see its saved tile preview when available (otherwise it shows the widget description and opening code), then tap **restore & place on home**.

This is especially useful if you accidentally remove a widget you had customized: the app restores the saved file itself, preserving those edits. It cannot recover a file that was permanently deleted from `.removed/`.

## Browse and share

The folder buttons open the active widgets directory or `.removed/` in the file manager. The optional local server lets other devices on your network fetch files from the widgets directory. It has no authentication, so start it only on a trusted network and stop it when you are done.

The app requires the `python` and `procps-ng` packages.
