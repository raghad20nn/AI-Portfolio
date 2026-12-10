# GrowthPilot AI — Marketing & Business Intelligence

An evolution of my earlier Coffee Intelligence AI Agent, expanding brand monitoring into a broader marketing, sales and social media automation prototype.

![GrowthPilot workflow architecture](growthpilot-workflow.svg)

*Architecture illustration, not a screenshot of the running n8n editor.*

## What it does

- Instagram analytics: retrieves media insights through Zernio and compares reach, views, engagement, saves, shares and available watch-time metrics.
- Content intelligence: compares performance by post age, identifies content patterns and proposes measurable A/B experiments.
- Marketing decision support: generates content ideas, hooks, recommendations and weekly planning outputs.
- Customer and sales intelligence: drafts responses, identifies customer intent and prioritizes leads.
- Competitive intelligence: extends the original coffee monitoring concept to brand news, branch openings, expansion, products and partnerships, with source links and deduplication.
- Planned operational integrations: Google Sheets reporting, weekly research scheduling, and approval-gated publishing and messaging.

## Technology stack

| Technology | Purpose |
| --- | --- |
| n8n | Workflow orchestration and automation |
| Google Gemini | Generative AI analysis and recommendations |
| Zernio API | Instagram account and media analytics integration |
| Tavily API | Market and competitor research module |
| JavaScript / JSON | Data transformation, KPI calculations and workflow configuration |
| Google Sheets | Reporting integration in the expanded design |
| Webhooks | Event intake and approval-based automation design |

## Validation and business value

The Instagram analytics path was tested using a connected Instagram account and produced an AI-generated performance report. The report distinguished distribution from engagement, identified high-share content, and suggested experiments to improve hooks, retention and saves. These are observations and hypotheses, not proof of causation or guaranteed future views.

The expanded market research, reporting, publishing and messaging integrations require credentials, permissions and end-to-end testing. Publishing and messaging are not enabled by default. No API keys or private account data are included here.

This project demonstrates practical API integration, data analytics, generative AI, workflow automation and marketing decision support. It can help businesses reduce manual analysis and turn social media and market information into actionable plans.

## Earlier version: Coffee Intelligence AI Agent

The original prototype focused on weekly brand monitoring relevant to Jordan.

```mermaid
flowchart LR
 A[Manual trigger] --> B[Google Sheets brand list]
 B --> C[Tavily Search]
 C --> D[AI analysis]
 D --> E[JavaScript structured output]
 E --> F[Google Sheets report]
```

The original workflow export was not recovered. The current page documents the evolution and architecture; the expanded workflow JSON is not published here.
