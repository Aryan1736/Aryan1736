<picture>
  <source media="(max-width: 600px)" srcset="./assets/search-mobile.svg">
  <img src="./assets/search.svg" width="100%" alt="Aryan Bagchi · Backend Engineering / AI Systems · A hierarchical nearest-neighbor search">
</picture>

<p align="center">
  <img src="./assets/typing.svg" alt="Building backends and AI agents. Probably watching football right now."><br>
  <a href="https://linkedin.com/in/aryan-bagchi-061585323"><img src="./assets/linkedin.svg" alt="LinkedIn" height="30"></a>
  <a href="mailto:aryanbagchi17@gmail.com"><img src="./assets/email.svg" alt="Email Aryan" height="30"></a>
</p>

## <img src="./assets/headings/braces.svg" width="22" alt=""> About me

```cpp
struct Aryan {
  string college = "IIIT Bhubaneswar";
  vector<string> interests = {
    "Backend engineering",
    "AI systems",
    "Low-level programming"
  };

  string fuel = "Curiosity";
  string offline = "Football ⚽";
};
```

## <img src="./assets/headings/orbit.svg" width="22" alt=""> Currently exploring

<picture>
  <source media="(max-width: 600px)" srcset="./assets/interests-mobile.svg">
  <img src="./assets/interests.svg" width="100%" alt="Building AI agents and backend systems. Exploring LLM inference and database internals. Learning distributed systems. Open to collaborating on developer tools.">
</picture>

## <img src="./assets/headings/graph.svg" width="22" alt=""> Things I've built

<p><a href="https://github.com/Aryan1736/Twiggy-Genie"><picture>
  <source media="(max-width: 600px)" srcset="./assets/Twiggy-Genie-sm.svg">
  <img src="./assets/Twiggy-Genie.svg" width="100%" alt="Twiggy Genie · TypeScript · MCP · PostgreSQL · View repository">
</picture></a></p>

**What if the group chat could order dinner?**<br>
Genie builds a shared cart through MCP tools. The backend checks dietary rules and budgets, then asks for approval before placing a simulated order. [Try Genie ↗](https://twiggy-genie.0w7datzr76g66.ap-southeast-2.cs.amazonlightsail.com/)

<details>
<summary><b>Under the hood</b> — How Twiggy Genie handles an order</summary>

```mermaid
flowchart TD
  UI[React chat] --> G[Genie agent]
  G <-->|intent| L[Gemini]
  G --> C[MCP client] --> S[MCP server]
  S --> B[Commerce backend]
  B --> P{Diet and budget OK?}
  P -->|yes| A[Preview and user approval]
  A -->|twice for high value| O[Simulated order]
  A -->|once otherwise| O
  O --> DB[(PostgreSQL)]
  P -->|no| R[Reject change]
  classDef navy fill:#0b1a2e,stroke:#22d3ee,color:#f0f6fc
  classDef mint fill:#10324a,stroke:#5ef2d6,color:#5ef2d6
  class UI,C,S,L,B,DB,R navy
  class G,P,A,O mint
```

</details>

<p><a href="https://github.com/Aryan1736/SatGuard"><picture>
  <source media="(max-width: 600px)" srcset="./assets/SatGuard-sm.svg">
  <img src="./assets/SatGuard.svg" width="100%" alt="SatGuard · Python · PyTorch · FastAPI · View repository">
</picture></a></p>

**Is that spike normal for this spacecraft?**<br>
SatGuard replays recorded NASA telemetry and flags unusual stretches of data. A React dashboard lets you compare the model’s scores with the original signal.

<details>
<summary><b>Under the hood</b> — How SatGuard detects anomalies</summary>

```mermaid
flowchart TD
  D[Recorded NASA SMAP / MSL] --> S[Chronological split]
  S --> T[Fit scaler on training data]
  T --> W[Scale and window signals]
  W -->|train| M[Fit detector]
  M --> V[Score validation windows]
  V --> H[Select alert threshold]
  M --> I[Score replay windows]
  H --> A[Group anomalous intervals]
  I --> A --> R[Investigate in dashboard]
  classDef navy fill:#0b1a2e,stroke:#22d3ee,color:#f0f6fc
  classDef mint fill:#10324a,stroke:#5ef2d6,color:#5ef2d6
  class D,S,T,W,V,I navy
  class M,H,A,R mint
```

</details>

<p><a href="https://github.com/Aryan1736/VectorDB"><picture>
  <source media="(max-width: 600px)" srcset="./assets/VectorDB-sm.svg">
  <img src="./assets/VectorDB.svg" width="100%" alt="VectorDB · C++17 · HNSW · Ollama · View repository">
</picture></a></p>

**How many vectors can you skip and still find your nearest neighbors?**<br>
I built a vector database from scratch in C++ to compare HNSW and KD-tree search with a full scan. Locally, Ollama can answer questions using the retrieved passages. [Try VectorLab ↗](https://vectorlab-demo.onrender.com/)

<details>
<summary><b>Under the hood</b> — How VectorDB finds similar vectors</summary>

```mermaid
flowchart TD
  Q[Local text query] --> E[Ollama embedding]
  E --> V[Query vector]
  N[Numeric input] --> V
  V --> M[Cosine / Euclidean / Manhattan]
  M --> S[HNSW / KD-tree / full scan]
  D[(In-memory vectors)] --> S
  S --> K[Nearest matches]
  K -. optional local RAG .-> P[Passages and question]
  P --> O[Ollama answer]
  classDef navy fill:#0b1a2e,stroke:#22d3ee,color:#f0f6fc
  classDef mint fill:#10324a,stroke:#5ef2d6,color:#5ef2d6
  class Q,N,E,D,M,P navy
  class V,S,K,O mint
```

</details>

## <img src="./assets/headings/layers.svg" width="22" alt=""> My toolbox

<p align="center">
  <img src="./assets/icons/languages.svg" width="276" alt="Languages · C, C++, Java, Python, TypeScript, JavaScript">
  <img src="./assets/icons/backend.svg" width="276" alt="Backend · Node.js, Express, FastAPI, Spring Boot">
  <img src="./assets/icons/data.svg" width="276" alt="Databases · PostgreSQL, MongoDB, MySQL, Redis">
  <img src="./assets/icons/ml.svg" width="276" alt="AI and machine learning · PyTorch, scikit-learn, NumPy, pandas, OpenCV">
  <img src="./assets/icons/web.svg" width="276" alt="Frontend · React, Next.js, Tailwind CSS, Vite">
  <img src="./assets/icons/tools.svg" width="276" alt="Cloud and tools · AWS, Docker, Git, GitHub, Maven, Vercel">
</p>

## <img src="./assets/headings/pulse.svg" width="22" alt=""> GitHub activity

<p align="center">
  <img src="https://raw.githubusercontent.com/Aryan1736/Aryan1736/output/stats.svg" alt="Public non-fork repositories, contributions shown on GitHub and active days" width="410">
  <img src="https://raw.githubusercontent.com/Aryan1736/Aryan1736/output/languages.svg" alt="Most used primary languages by public non-fork repository count" width="410">
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Aryan1736/Aryan1736/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Aryan1736/Aryan1736/output/snake.svg" width="100%" alt="A snake follows active days on Aryan1736’s GitHub contribution calendar">
</picture>

<img src="./assets/wave.svg" width="100%" alt="return 0;">
