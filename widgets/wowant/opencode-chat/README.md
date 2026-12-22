# OpenCode Chat

Russian interface for OpenCode 2 on Omalauncher. Set up a provider and a chat model in OpenCode first. Tap ↗ in an empty chat to load models. In an existing chat it opens that session in the terminal.

The embedded Node.js helper is fixed source code passed to Node with `sh(helper)`. Prompts, IDs and paths are separate arguments. The helper starts the local OpenCode service if needed and reads its credentials at runtime. It stores chat state under `~/.local/state/opencode/store-chat.json`. Messages are visible on the home screen.

Prompts and selected images are sent through OpenCode to the configured provider. The picker lists folders shared with Omalauncher. It copies selected images into a temporary directory and removes that directory after reading them. Deleting a session after confirmation deletes it in OpenCode too.
