# AI Management Center

**Store description:** Privacy-first OpenCode dashboard with opt-in session, usage, and system telemetry.

All data permissions start off. The home-screen power button pauses every source while preserving individual choices. OpenCode and Linux telemetry are local and separately opt-in; provider usage and public exchange rates each require separate consent. Android battery collection has a separate opt-in and displays a field-by-field disclosure before acceptance; it runs through the gated local `omalauncher battery` command. Other Android device/network sources and the installed-agent catalog are not collected. Android native OWL sources are avoided because OWL cannot gate their reads on widget consent.

The OWL runtime retains the last HTTP response when a source URL becomes `null`; revocation masks these values and pauses requests, but physical cache clearing requires a widget or launcher restart. See the project's [security audit](https://github.com/edevsiv/DashboadOm-AI/blob/main/audit.md) and [data-source details](https://github.com/edevsiv/DashboadOm-AI/blob/main/docs/DATA-SOURCES.md).
