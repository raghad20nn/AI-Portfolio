# Coffee Intelligence AI Agent — n8n

Work-in-progress brand monitoring prototype for tracking branch openings, menu updates and partnerships relevant to Jordan.

## Workflow design

```mermaid
flowchart LR
 A[Manual trigger] --> B[Google Sheets brand list]
 B --> C[Tavily Search]
 C --> D[AI analysis]
 D --> E[JavaScript structured output]
 E --> F[Google Sheets report]
```

Intended report fields: brand, change detected, event summary, relevance to Jordan, date and source link. The earlier coffee-brand prototype was explored, but its workflow export has not been recovered. This folder documents the design; it is not a working end-to-end demo.
