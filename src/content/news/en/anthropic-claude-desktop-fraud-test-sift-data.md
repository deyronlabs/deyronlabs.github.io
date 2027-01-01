---
title: "Anthropic pulls a Claude Desktop fraud test that collected device data, and says chat titles went to fraud vendor Sift"
summary: "Anthropic says a fraud-prevention test ran in Claude Desktop from 15 to 27 December 2026 for fewer than 10% of eligible accounts, collecting device identifiers and hardware details, and that it is now removed. A second notice says chat titles, page addresses and some mobile locations were unintentionally shared with Sift. Anthropic says it did not read chats or documents."
seoTitle: "Anthropic removes Claude Desktop fraud test"
seoDescription: "Anthropic says a Claude Desktop test ran 15-27 Dec 2026 and that chat titles went to vendor Sift by mistake; both are being removed and data deleted."
lang: en
publishedAt: 2027-01-01T19:38:00Z
entities:
  - Anthropic
  - Claude Desktop
  - Sift
topics:
  - Privacy
  - Safety
  - Policy
translationKey: anthropic-claude-desktop-fraud-test-sift-data
image: /images/news/anthropic-claude-desktop-fraud-test-sift-data-2027-01-01.jpg
imageAlt: "Deyron Labs graphic: Anthropic pulls a Claude Desktop fraud test that ran 15 to 27 December on under 10% of accounts; chat titles were also shared with vendor Sift"
sources:
  - title: "Removing a fraud prevention test from Claude"
    url: "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude"
    publisher: "Anthropic (read 1 January 2027, stored copy)"
    primary: true
  - title: "Chat titles and location data erroneously shared with our fraud prevention provider"
    url: "https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider"
    publisher: "Anthropic (read 1 January 2027, stored copy)"
    primary: true
  - title: "The Rundown AI, 1 January 2027 (newsletter; reports the lawsuit and an apology)"
    url: "https://therundownai.beehiiv.com/p/the-rundown-s-2027-ai-predictions"
    publisher: "The Rundown AI"
    primary: false
---

## What happened

Anthropic published two support notices about data handling in Claude. The first says a fraud-prevention test ran in Claude Desktop from 15 to 27 December 2026 to find accounts tied to bulk fake-account creation and resale. The second says Anthropic unintentionally sent chat titles, page addresses and, in limited cases, mobile location to Sift, a vendor it uses to detect fraud. Anthropic says the test did not read users' chats, documents or anything they typed, that the test is switched off, and that it is deleting the data collected.

## Key details

- **Who was affected by the test:** fewer than 10% of Free, Pro, Max and Ultra accounts that used Claude Desktop, per Anthropic. It says the test never ran on Team, Enterprise, API or terminal Claude Code, and that personal accounts on work devices may have been included.
- **What the test collected (varied by device):** hashed device identifiers, hardware serial numbers and TPM public keys; processor, memory, graphics card and disk model; operating system, disk-encryption and antivirus status; connection type, including VPN or proxy use; time zone, language and country; whether the device was remotely accessed or managed by an employer or school; and whether certain tools that disguise a device were present.
- **What Anthropic admits:** the code was "broader than the test needed" and "could have allowed for access to data that we did not collect." It says it will be more transparent when running similar tests.
- **Fix:** updating Claude Desktop removes the inactive code (Anthropic lists versions 20.3155.2 stable and 20.9373.0 or higher). Similar iOS and Android code is turned off.
- **The Sift notice:** chat, project and artifact titles, which can include prompts verbatim, were shared for Claude on the web and Claude Desktop (all plans) from June 2024 to December 2026, with shorter windows for Claude Code on the web, Claude Code in Claude Desktop and Claude Duet. Full conversations and API traffic were not shared, Anthropic says, and Sift says it does not use the data to train its models. Mobile location may have reached Sift for users who had granted location access on apps released between September 2025 and July 2026. Anthropic says it is auditing data shared with all other vendors.
- **Reported, not in Anthropic's notices:** The Rundown AI's 1 January newsletter reports that two subscribers filed a proposed class action on Wednesday, and that an Anthropic engineering leader apologized for both incidents on X. We have not read the filing or the post.

## Why it matters

The notices turn earlier reports about Claude Desktop into Anthropic's own account: a test gathered device-level data from a share of consumer accounts, and a separate setup sent chat titles to a vendor for about two and a half years. Titles can contain what a person typed, so the second issue matters even though full chats were not shared. Users on affected plans can update the apps and read both notices for the exact product and date ranges.

> Disclosure: Claude is made by Anthropic and is one of the AI tools Deyron Labs uses to research and draft articles, including this one, which is about Anthropic. All statements about the test and the data sharing are Anthropic's own, read from its support pages on 1 January 2027.
