
# Multi-Agent System Architecture

```mermaid
flowchart TD
    A[Student Input] --> B[UserProxyAgent]
    B --> C[GroupChatManager]
    C --> D[Tutor Agent]
    D --> E[Quiz Generator Agent]
    E --> F[Evaluator Agent]
    F --> G[Consolidated Learning Report]
    G --> H[Conversation Termination]
    C --> I[Conversation Logs]
```
