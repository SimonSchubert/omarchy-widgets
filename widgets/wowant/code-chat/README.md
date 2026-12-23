# Code Chat

Chat with OpenCode 2 from your Omalauncher home screen. The widget supports English and Russian.

Set up a provider and a chat model in OpenCode first. If the model list is empty, tap **↗** in a new chat to load it.

- Tap the **model name** to switch models. Tap **☆** to pin a favorite.
- Tap **+** for a new chat or **Sessions** to pick up an earlier conversation. In an existing chat, **↗** opens that session in the terminal.
- Tap **📎** to attach images from folders you’ve shared with Omalauncher (20 MB total).

Your conversation is visible on the home screen. OpenCode sends your messages and attachments to your chosen provider. **Deleting a session here also deletes it in OpenCode.**

## Battery use

Tap the status bar above the message box to choose how long OpenCode stays running when idle. Sending a message starts it again.

If OpenCode drains your battery even when idle, try disabling its file watcher. This helped on our phone with OpenCode 2.6.6. **Finish any running tasks first** — changing this setting stops the service for all clients.

```bash
opencode service set env OPENCODE_FILEWATCHER_DISABLE 1
```

You may need to reload OpenCode manually after editing files. To turn file watching back on:

```bash
opencode service unset env OPENCODE_FILEWATCHER_DISABLE
```
