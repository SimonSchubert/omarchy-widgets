# code chat

A home-screen chat for OpenCode 2 on Omalauncher. The interface follows the device language (English and Russian). Set up a provider and a chat model in OpenCode first. Tap ↗ in an empty chat to load models; in an existing chat it opens that session in the terminal.

Tap the model name to switch models. The header updates immediately. If you send a message while the selection is being saved, it waits for confirmation. Tap ☆ beside a model to keep it at the top of the list across restarts. Tap ★ to remove it from favorites.

Opening Sessions preloads recent messages from up to seven other chats. The widget keeps previews of up to eight chats in memory, with up to twelve messages each. A preview may be out of date while the selected session loads. You can start typing in a new chat immediately; sending becomes available once the widget confirms the destination.

The widget embeds its Node.js and Python helpers. On first use it writes them to `~/.local/state/opencode/code-chat-2.mjs` and `~/.local/state/opencode/code-chat-idle-2.py`; prompts, IDs and paths are passed to them as separate arguments. The helper starts the local OpenCode service when needed, reads its credentials at runtime, and stores chat state in `~/.local/state/opencode/store-chat.json`. Messages, Markdown tables and code blocks are visible on the home screen.

Prompts and selected images are sent through OpenCode to the configured provider. The picker lists folders shared with Omalauncher. It copies selected images into a temporary directory and removes that directory after reading them. Deleting a session after confirmation deletes it in OpenCode too.

Tap the status row under the conversation to manage the service. There you can choose an idle timeout or energy-saving mode, check the idle countdown, and stop the service now after confirmation. Auto-stop stops the service when idle according to the battery state; sending a message starts it again automatically.

Before stopping, the widget refreshes the selected conversation so the last reply stays visible. If the refresh fails, auto-stop waits and retries. A new task also postpones shutdown.

## Battery use on Android

OpenCode's file watcher can cause high battery drain on Omalauncher, even when the service is idle. On our test phone with OpenCode 2.6.6, disabling the watcher resolved the excess background load. This setting affects every client of the shared service. Finish active tasks first: changing the service configuration stops the service.

```bash
opencode service set env OPENCODE_FILEWATCHER_DISABLE 1
```

This sets `OPENCODE_FILEWATCHER_DISABLE=1` for future service starts. After editing files, you may need to reload OpenCode manually to pick up changes. To restore the default:

```bash
opencode service unset env OPENCODE_FILEWATCHER_DISABLE
```
