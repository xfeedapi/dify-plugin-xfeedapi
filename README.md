# XFeedAPI Dify Plugin

Official Dify tool plugin for **[XFeedAPI](https://xfeedapi.com)**, a REST API for public X (Twitter) data.

Read user profiles, user timelines, advanced tweet search, tweets by ID, replies, followers, list timelines, and trending topics inside your Dify Workflows, Chatflows, and Agents. Paginated tools return `has_next_page` and `next_cursor`, and accept `cursor` for the next page.

## Included Tools

| Tool | Endpoint | Cursor |
| --- | --- | --- |
| **Get User Profile** (`get_user_profile`) | `GET /twitter/user/info` | — |
| **Get User Tweets** (`get_user_tweets`) | `GET /twitter/user/last_tweets` | yes |
| **Advanced Tweet Search** (`search_tweets`) — `query` + `query_type` Latest or Top | `GET /twitter/tweet/advanced_search` | yes |
| **Get Tweets by IDs** (`get_tweets_by_ids`) — up to 50 IDs | `GET /twitter/tweets` | — |
| **Get Tweet Replies** (`get_tweet_replies`) | `GET /twitter/tweet/replies` | yes |
| **Get User Followers** (`get_user_followers`) — up to 100 per page | `GET /twitter/user/followers` | yes |
| **Get Trending Topics** (`get_trends`) — trending, news, sports, entertainment | `GET /twitter/trends` | — |
| **Get List Tweets** (`get_list_tweets`) | `GET /twitter/list/tweets` | yes |

Every tool also accepts `fresh` (boolean) to skip the gateway cache. Cached responses return `X-Cache: HIT` and cost 50% of base credits.

## Setup & Authentication

1. Install **XFeedAPI** from Dify Marketplace.
2. Create an account at https://xfeedapi.com and an API key (`xf_...`) at https://xfeedapi.com/dashboard/keys. New accounts get **5,000 free trial credits for 14 days**, no credit card required.
3. Open **Authorize** on the XFeedAPI plugin in Dify and paste your `xf_...` key. The plugin sends it as the `X-API-Key` header to `https://api.xfeedapi.com`.
4. XFeedAPI has no dedicated account endpoint, so Dify validates the key with one public profile lookup: `GET https://api.xfeedapi.com/twitter/user/info?userName=xfeedapi` (billed as a normal profile lookup).

## Migrating from twitterapi.io (HTTP 410)

Effective December 19, 2026, `api.twitterapi.io` permanently returns `HTTP 410 Gone` (`service_discontinued`).

- **Custom HTTP Request tools in Dify:** Change the request host from `https://api.twitterapi.io` to `https://api.xfeedapi.com` and pass `X-API-Key: xf_...`.
- **Dify Marketplace plugin (`xfeedapi/xfeedapi`):** Authorize your `xf_...` key once and wire all 8 read-only tools directly into Workflows, Chatflows, and Agents (validation runs one billable `GET /twitter/user/info?userName=xfeedapi` lookup).
- **Scope & roadmap:** Public X data operations across 37 live `/twitter/*` routes with zero cookies required. Managed real-time Author & Keyword Webhooks and SSE/WebSocket streams are in active V2 development (cached REST polling is live today).
- **Billing:** `5,000` free trial credits (14 days, no card, `0.2 QPS`, `5` search calls/day), `+10%` first top-up bonus on `$25+` packs (up to `250,000` cr), Whop (Card/Apple Pay), direct Alipay (CNY), NOWPayments Crypto (`+5%`), and x402 Base USDC.
- **Guides:** [n8n, Dify & MCP Migration](https://xfeedapi.com/docs/n8n-dify-twitter-api-migration) · [Agent Playbook (`/migrate.md`)](https://xfeedapi.com/migrate.md) · [Compare Alternatives (`/vs`)](https://xfeedapi.com/vs) · [Full Migration Guide](https://xfeedapi.com/docs/twitterapi-io-migration)

## Usage Examples

- Agent prompt: "Find the latest English tweets about Dify with at least 50 likes" → `search_tweets` with `query: dify lang:en min_faves:50`.
- Workflow: `get_user_profile` → `get_user_followers` (loop on `next_cursor`) to build an audience list.
- Chatflow: "What is trending in sports on X right now?" → `get_trends` with `tab: sports`.

## Pricing

XFeedAPI is pay-as-you-go: $1 = 100,000 non-expiring credits (`$0.120/1K` timelines, `$0.100/1K` batch IDs, `$0.250/1K` search, `$0.180/1K` single profiles, `$0.030/1K` batch profiles & followers; `4–20 QPS` paid). 4xx and 5xx responses cost 0 credits. Free Trial accounts include 5 search requests per day (`0.2 QPS`). See https://xfeedapi.com/pricing for per-endpoint rates.

## Connection & Links

- **Source Repository:** https://github.com/xfeedapi/dify-plugin-xfeedapi
- **XFeedAPI:** https://xfeedapi.com
- **API Documentation:** https://xfeedapi.com/docs
- **Privacy Policy:** https://xfeedapi.com/privacy
- **Support Contact:** support@xfeedapi.com

## License

[MIT](LICENSE)
