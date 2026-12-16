# Privacy Policy

This privacy policy describes how the **XFeedAPI** plugin for Dify handles data.

## What the plugin sends

When a Dify Workflow, Chatflow, or Agent invokes an XFeedAPI tool (or validates credentials), the plugin sends HTTPS GET requests to the XFeedAPI gateway (`https://api.xfeedapi.com/twitter/*`) containing:
- The tool inputs: X handles, user IDs, tweet IDs, list IDs, search queries, trend tab, and the optional `cursor` and `fresh` parameters
- Your XFeedAPI API key in the `X-API-Key` HTTP header

No other third party receives data from this plugin.

## What the plugin collects, stores, or logs

The plugin itself does not collect, store, persist, or log any user queries or personal data. It holds no local database and writes no files between invocations. Your API key is stored by Dify as an encrypted provider credential.

## How XFeedAPI processes requests

XFeedAPI processes API requests to return public X data and records operational account and usage metadata (endpoint, timestamp, credits used, and rate-limit counters) for billing and abuse prevention. See XFeedAPI's privacy policy at https://xfeedapi.com/privacy.

## Contact

Questions about this privacy policy: privacy@xfeedapi.com
