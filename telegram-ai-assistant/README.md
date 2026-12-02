# Telegram AI Assistant — Text & Voice (n8n)

Educational automation prototype adapted from an existing n8n course workflow. The public version preserves the architecture for forms, Telegram messages, speech-to-text, language models and text-to-speech, with private configuration removed.

## Workflow
```mermaid
flowchart TD
    A[Demo registration form] --> B[Demo Airtable record - disabled]
    B --> C[AI confirmation]
    C --> D[Demo notification - disabled]
    E[Telegram trigger] --> F{Text or voice?}
    F -->|Text| G[Groq chat model]
    G --> H[Telegram text reply]
    F -->|Voice| I[Download audio]
    I --> J[Whisper transcription]
    J --> K[Groq chat model]
    K --> L[Text to speech]
    L --> M[Telegram audio reply]
```

## Files
- [Sanitized n8n workflow JSON](workflow.demo.json)

## Import and configure
1. Import the JSON into a private n8n test instance.
2. Configure your own Telegram and Groq credentials; review the configured model availability.
3. Use a dedicated test bot and fictional messages only. The workflow is inactive on import.
4. Optional: configure an isolated demo Airtable base and authorized test notification destination before enabling the disabled registration nodes.
5. Test both text and voice paths before activation.

## Privacy and limitations
All original credential references, private chat IDs, database identifiers and instance metadata were removed or replaced. The unrestricted registration lookup tools were removed, and the agents now handle general demo questions only. Do not connect real student records to a public bot. This sanitized adaptation has not been executed end-to-end; credentials and live service configuration are required. No production readiness or measured performance is claimed.
