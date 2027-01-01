# VARTA Awakening — India's Knowledge & Conversation Network

**VARTA Awakening** is an independent Indian knowledge and conversation network for sharing ideas and having thoughtful conversations about science, Indian knowledge, sound and NADA, culture, nature, and world affairs.

🌐 **Live site:** https://ashubagri.github.io/Varta/  
▶️ **Official YouTube:** https://www.youtube.com/@VartaAwakening  
🔎 **Search:** https://ashubagri.github.io/Varta/search.html  
👥 **Discover members:** https://ashubagri.github.io/Varta/discover.html  
💬 **Community posts:** https://ashubagri.github.io/Varta/posts.html  
📝 **Contribute knowledge:** https://ashubagri.github.io/Varta/contribute.html  
🔐 **Join or sign in:** https://ashubagri.github.io/Varta/login.html

## Research access and reuse

VARTA preserves free individual investor research while requiring prior written permission for systematic extraction, bulk republication, AI dataset creation from protected VARTA compilation, or commercial replication. Read the [Public Research Access & Reuse Policy](research-use-policy.html). The technical baseline and read-only exposure audit are documented in [docs/RESEARCH-PROTECTION-ARCHITECTURE.md](docs/RESEARCH-PROTECTION-ARCHITECTURE.md) and [docs/RESEARCH-EXPOSURE-AUDIT.md](docs/RESEARCH-EXPOSURE-AUDIT.md). The policy is a draft pending Indian legal review; no claim is made that copying can be technically prevented.

## Official media and reference kit

- [VARTA Awakening Media & Reference Kit](https://ashubagri.github.io/Varta/press.html) — official project description, editorial principles, founder profile and verified links.

## Public knowledge library

- [India's Forgotten Shareholders](https://ashubagri.github.io/Varta/forgotten-shareholders.html) — free public-interest research and guidance on historic company shares, unclaimed dividends, IEPF and official investor-help routes.

These are important public editorial pages for readers and search engines. The canonical sitemap is available at [sitemap.xml](https://ashubagri.github.io/Varta/sitemap.xml).

- [Science & Technology](https://ashubagri.github.io/Varta/science.html)
- [Indian Knowledge](https://ashubagri.github.io/Varta/indian-knowledge.html)
- [Sound & NADA](https://ashubagri.github.io/Varta/sound-nada.html)
- [Culture & Nature](https://ashubagri.github.io/Varta/culture-nature.html)
- [World Affairs](https://ashubagri.github.io/Varta/world-affairs.html)
- [Resources](https://ashubagri.github.io/Varta/resources.html)
- [Hydrogen Awakening Knowledge Archive](https://ashubagri.github.io/Varta/hydrogen-awakening-archive.html)
- [VARTA Knowledge Graph](https://ashubagri.github.io/Varta/knowledge-graph.html)
- [Consciousness & Sound](https://ashubagri.github.io/Varta/consciousness-sound-ancient-wisdom.html)
- [Shiva–Shakti, Attraction, Energy & Matter](https://ashubagri.github.io/Varta/shiva-shakti-attraction-energy-matter.html)
- [Vedic Fire Rituals & Agnihotra](https://ashubagri.github.io/Varta/vedic-fire-rituals-agnihotra.html)
- [Sunrise Agnihotra](https://ashubagri.github.io/Varta/sunrise-agnihotra-ritual-mantra.html)
- [Nada Yoga and Inner Sound](https://ashubagri.github.io/Varta/nada-yoga-inner-sound.html)
- [Vedic Sound, Mantra & NADA Science](https://ashubagri.github.io/Varta/vedic-sound-mantra-nada-science.html)

## Grow VARTA

A practical, zero-budget launch and community-growth checklist is maintained in [GROWTH_PLAN.md](GROWTH_PLAN.md). It focuses on reliability, useful recurring discussions, genuine community participation, and search discoverability—not vanity metrics or paid promotion.

Public crawl guidance and a sitemap are provided in [robots.txt](robots.txt) and [sitemap.xml](sitemap.xml). Sitemap submission is a hint to search engines, not a guarantee of indexing.

## Project goals

- Give people a simple place to publish posts and discuss ideas.
- Help members discover profiles, follow people and find conversations.
- Encourage respectful, useful and evidence-aware public discussion.
- Explore science, Indian knowledge, sound, culture, nature and world affairs in one community.
- Build a foundation that can grow responsibly with member feedback.

## Current features

The repository currently includes a static web frontend hosted with GitHub Pages and uses Supabase for authentication and persistent community data.

- Email registration, sign-in and password-reset request flow.
- Member profiles with display names, usernames and bios.
- Community posts and a following feed.
- Likes, replies and reposts.
- Follow and unfollow controls.
- Member discovery and keyword search across profiles and posts.
- Activity and notification pages.
- Member reporting for posts, replies, and profiles, with private report records and a documented owner review workflow ([MODERATION.md](MODERATION.md)).
- Member knowledge suggestions for new guides, sources, corrections and discussion questions, with private submission history and a moderator-only editorial review queue.
- Responsive page layouts and shared navigation.

This is an evolving project. Feature availability and production readiness should be verified as development continues; this README is not a claim of a completed security or accessibility audit.

## Main pages and files

- `index.html` — public homepage and project introduction.
- `science.html`, `indian-knowledge.html`, `sound-nada.html`, `culture-nature.html`, `world-affairs.html` — public subject hubs.
- `hydrogen-awakening-archive.html`, `knowledge-graph.html` — knowledge archive and topic connections.
- `login.html` — registration, sign-in and password-reset request.
- `posts.html` — community feed and post interactions.
- `profile.html` — signed-in member profile editing.
- `member.html` — public member profile.
- `discover.html` — member directory.
- `search.html` — search for posts and profiles.
- `activity.html` — community activity.
- `notifications.html` — member notifications.
- `sitemap.xml` — canonical list of public URLs submitted to search engines.
- `robots.txt` — crawler access guidance.
- `js/supabase-client.js` — browser-side Supabase client configuration.
- `css/style.css` — shared styles.

## Technology

- HTML, CSS and browser JavaScript.
- GitHub Pages for static hosting.
- Supabase Auth and PostgreSQL-backed data.

## Contributing

Bug reports, focused feature proposals and code contributions are welcome. Please read:

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Contributing Guidelines](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Accessibility Statement](ACCESSIBILITY.md)

Use the repository's issue templates to report a reproducible bug or propose an improvement. Never include passwords, tokens, private messages or personal information in public issues.

## Security notes

The frontend uses a Supabase publishable key, which is designed for browser use. Access to data must be enforced by Supabase Row Level Security (RLS) and appropriate policies; a publishable key is not a substitute for access control. Never put a Supabase service-role key, password or other privileged secret in client-side code.

## Project status

VARTA is under active development. Before inviting a larger audience, continue testing registration, account recovery, database permissions, abuse reporting, mobile usability and privacy protections.

## License

No open-source license has been selected for this repository yet. Until a license is added, do not assume that others have permission to reuse, distribute or modify this project's code.