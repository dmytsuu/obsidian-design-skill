# <Product name> · Obsidian product context

Product truth and approved Obsidian configuration for this project. Obsidian's identity is defined by the skill, not here. Keep this prose and the config block consistent; the config block wins.

## Product

<One paragraph: what the product makes possible, for whom, in what situation.>

## Primary workflows and actions

1. <Most important job>
2. <Next job>

Primary actions that are never more than one step away: <list>.

## Information hierarchy

<What matters most on the main surfaces, in order.>

## Environment and frequency

<Where and how it is used: desk, outdoors, in motion, glance length. Which actions happen constantly versus rarely.>

## Targets

<Each platform, app type, layout profile, and the capability profile file that backs it. "Unverified" if no profile exists yet.>

## Brand

<Accent and on-accent color, color mode, any type extension, established theme to preserve.>

## Open questions

<Facts not yet confirmed. Do not invent them.>

```json obsidian-config
{
  "schemaVersion": "2.1.0",
  "product": {
    "name": "Example Tracker",
    "purpose": null,
    "audience": null,
    "workflows": [],
    "primaryActions": [],
    "informationHierarchy": [],
    "environment": [],
    "inferred": []
  },
  "interactionFrequency": {},
  "targets": [
    {
      "targetId": "web-main",
      "platform": "web",
      "appType": "webApp",
      "layoutProfile": "wide",
      "desiredFidelity": "F3",
      "profile": null,
      "stack": null
    }
  ],
  "inputs": ["pointer", "keyboard", "touch"],
  "accessibility": { "standard": "WCAG 2.2 AA", "commitments": [] },
  "brand": { "accent": null, "onAccent": null, "colorMode": "functional", "typeExtension": [], "establishedTheme": false },
  "data": { "visualization": false, "seriesCount": null, "criticalLiveValues": [] },
  "constraints": [],
  "dials": { "preset": "default", "values": {} },
  "overrides": [],
  "openQuestions": []
}
```
