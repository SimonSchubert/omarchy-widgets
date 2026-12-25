# task databases for Omalauncher

Shows tasks from Notion.

A home-screen widget for Android that brings tasks from multiple Notion databases into one list. Tap the title to choose sources, filter by due date or property, sort, group, and adjust the layout.

## Connect Notion

Tap **Connect Notion** and enter a Notion personal access token in the widget. Grant access only to the databases you want to use. The widget discovers data sources named exactly **Tasks** or **Задачи** and queries up to four sources. When it recognizes an assignee field, it filters tasks by the connected user. Available controls depend on your database properties.

Creating, completing or trashing tasks and saving shared view changes can modify Notion data. These actions require write access.

## Voice controls

Tap the title, tap the microphone, speak, then tap **Stop**. Review the proposed changes before tapping **Apply**. You can also type a request.

- “Show overdue tasks from the first database, grouped by project”
- “Tomorrow, large text, hide times”
- “Покажи просроченные из первой базы, сгруппируй по проектам”

Android handles speech recognition. A local Python script matches English and Russian phrases. **Ask agent** explicitly forwards the request to your configured launcher agent.

## Privacy

The widget uses OWL secret storage for the token and contacts the Notion API directly. Keep tokens, launcher state and live previews out of version control.

[Project repository](https://github.com/fogrew/omalauncher-notion-tasks)
