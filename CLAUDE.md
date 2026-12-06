# AI Agent Reliability Techniques - Project Memory

## Project Overview
High-density technical resource site for AI developers covering reliability techniques, RAG implementation patterns, and production best practices for agent engineering. Focus on developer-oriented content with practical metrics, benchmarks, and implementation guidance.

## Project Structure
Update project structure as the website changes.
```
/
├── README.md                     # Project documentation
├── CLAUDE.md                     # Project memory and instructions
├── CNAME                         # Custom domain configuration
├── index.html                    # Homepage: big headline, dithered heat calendar of 2026 (real daily message counts), year-in-review card, guides, heat-orange join band
├── images/maxpool-mark.svg       # Maxpool mark: a cream pooling window holding one heat-orange M (also the favicon)
├── favicon.ico                   # Favicon (16-64px), plus images/favicon-32.png, favicon-512.png, apple-touch-icon.png; made by design/make-favicons.py, linked from every page
├── images/maxpool-logo.png       # Full lockup (mark + lowercase "maxpool"), rendered from design/logo-lockup.html
├── images/maxpool-avatar.png     # Dithered "heat fill" mark, 1024px, for social avatars (made by design/make-dithered-marks.py)
├── images/maxpool-logo-dithered.png # Dithered mark + wordmark lockup, for covers and share images
├── images/maxpool_logo_color.jpeg # Previous logo (yellow tile, blue M), still used by older guide pages
├── year-in-review/
│   ├── 2025.html                # 2025 Year in Review
│   ├── 2026.html                # 2026 Year in Review (generated from the maxpool-2026 project, then restyled here: soft heat-map palette, chapter tabs, collapsed thread text)
│   └── 2026/media/              # Posters, lab tokens and share image for the 2026 review (the film itself is on Google Drive)
├── agent/
│   └── index.html               # AI Agent Reliability Techniques guide
├── rag/
│   └── index.html               # RAG Implementation Patterns guide
├── frameworks/
│   └── index.html               # AI Frameworks comparison guide
└── agent-architecture/           # Agent architecture documentation
    ├── CLAUDE.md                # Architecture-specific instructions
    ├── support-agent.md         # Support agent documentation
    ├── analytics/               # Analytics components
    ├── deployment/              # Deployment strategies
    ├── memory/                  # Memory management
    ├── observability/           # Monitoring and observability
    ├── orchestration/           # Agent orchestration
    ├── runtime/                 # Runtime configurations
    │   └── README.md
    ├── tools/                   # Agent tools and utilities
    │   └── README.md
    └── vector-db/               # Vector database implementations
        ├── index.html           # Vector database guide
        └── weaviate.md
```

## Design System
- **Colors (homepage and 2026 review):** graphite and heat. Warm graphite background (#161412), cream text (#F5EDE3), one heat-orange accent (#FF7A4D); data runs charcoal to rust to orange; sage (#8FC7B8) marks open weights
- **Shape:** square corners (2px) and 1px hairline borders; small data labels in Geist Mono
- **Typography (homepage and 2026 review):** Unbounded for headings, Geist for text; logo is images/maxpool-mark.svg
- **Typography:** Apple system fonts, clear hierarchy with section headers
- **Layout:** Responsive cards, tables with hover states, insight callouts
- **Metrics:** Color-coded badges (green/orange/red for low/medium/high)

## Technical Implementation
- **Format:** Long webpage 
- **Navigation:** Section-based scrolling, no pagination
- **Interactivity:** Hover effects, export functionality, responsive tables
- **Performance:** Optimized for fast loading, mobile-friendly

## Content Philosophy
- **High Information Density:** Practical metrics, benchmarks, real-world trade-offs
- **Developer-Focused:** Implementation details, code examples, architecture patterns  
- **Evidence-Based:** Performance improvements with specific percentages and benchmarks
- **Production-Ready:** Emphasis on scalability, monitoring, cost optimization

## Community Links
- **Primary:** [join.maxpool.dev](https://join.maxpool.dev) - GenAI community join link
- **Integration:** Links in headers and footers across all pages
- **Purpose:** Community building around AI development resources

## Development Notes
- All content maintains scientific accuracy with cited performance improvements
- Responsive design tested for mobile/tablet/desktop viewing
- Cross-browser compatibility verified for modern browsers