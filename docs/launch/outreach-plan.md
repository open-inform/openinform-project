# Outreach venues and publication plan

Research date: 2026-12-08. Community rules, megathreads, and channel norms can
change. Recheck them immediately before posting. No venue listed here has been
contacted by this launch preparation.

## Recommended order

| Priority | Venue | Audience and fit | Permission and readiness |
| --- | --- | --- | --- |
| 1 | [NetDev community through NetBox Labs](https://netboxlabs.com/community/) | NetBox operators, automation developers, and open-source contributors. The official page identifies NetDev Slack as the official chat home for NetBox. | Strong first venue. Ask a moderator which NetBox channel accepts project announcements before posting. The official page does not state a blanket promotion permission. |
| 2 | [NetBox GitHub Discussions](https://github.com/netbox-community/netbox/discussions) | NetBox users who can evaluate the plugin and discuss its integration behavior. | Request moderator approval and a category first. Upstream support discussions should not become an advertising channel. |
| 3 | [r/selfhosted](https://www.reddit.com/r/selfhosted/) | People who install and operate their own services. DeviceSim lowers the cost of evaluation. | Recent official threads identify the weekly New Project Megathread as the home for new projects. Use the current thread, not a standalone post or an old search result. Confirm the current rules in a logged-in browser. |
| 4 | Project blog and LinkedIn | A durable technical announcement and a professional network already familiar with the maintainer. | No community gate. Publish only after the quick start, screenshots, and demo are public. Disclose that it is your project. |
| 5 | [r/Ubiquiti](https://www.reddit.com/r/Ubiquiti/) | Ubiquiti equipment owners who may have supported spare hardware. | Potentially valuable but higher friction. Automated retrieval did not establish the current official self-promotion policy. Ask moderators before posting. |
| 6 | [Show HN](https://news.ycombinator.com/showhn.html) | Developers interested in protocol interoperability, controller architecture, and self-hosted infrastructure. | Hold until several external installations have surfaced and fixed basic problems. The official guidelines require something nontrivial that people can try and that the submitter personally worked on and is available to discuss. |
| 7 | A suitable Mastodon instance | Open-source, network-automation, and self-hosting readers, depending on the instance. | Follow instance rules, use alt text, and disclose authorship. No particular instance was selected by this research. |

## Do not target initially

- [r/homelab](https://www.reddit.com/r/homelab/wiki/rules/): the official
  rules wiki says links or posts promoting your own products or services are
  not allowed. Whether an open-source project would be treated differently is
  a moderator decision, not an assumption to make. Do not post without
  explicit permission.
- [r/networking](https://www.reddit.com/r/networking/about/rules/): search
  results identify a "No BlogSpam / Traffic re-direction" rule, but the full
  current text was not retrieved. A generic launch announcement is not the
  right starting point. A later substantive interoperability article may be
  relevant only after moderator review.
- [Ubiquiti Community](https://community.ui.com/): the audience is relevant,
  but the official pages retrieved during research did not expose applicable
  self-promotion rules. Ask community staff before posting, and keep the
  independence and trademark notices prominent.
- Generic open-source directories and "awesome" lists: useful only when the
  list's scope and contribution rules explicitly fit. Do not mass-submit the
  project or create low-quality backlinks.
- Product Hunt: the project currently benefits more from technical operators
  and reproducible reports than from a general product launch. Reconsider
  after documentation and installation feedback mature.

## Source notes

- NetBox Labs describes a free NetDev Slack community for network and
  infrastructure teams, automation builders, and open-source contributors,
  and calls it the official chat home for NetBox. Source:
  https://netboxlabs.com/community/.
- NetBox's official repository links to its discussion forum and Slack.
  Sources: https://github.com/netbox-community/netbox and
  https://github.com/netbox-community/netbox/discussions.
- The 2026-11-26 r/selfhosted megathread is evidence of the venue's recurring
  format, not a link to reuse:
  https://www.reddit.com/r/selfhosted/comments/1y6e3xm/new_project_megathread_week_of_26_nov_2026/.
  Select the newest thread when publishing.
- The r/homelab rules source is
  https://www.reddit.com/r/homelab/wiki/rules/. Search indexing exposed the
  relevant rule even though direct automated Reddit retrieval was limited.
- The official Show HN guidelines say the work must be something people can
  try, nontrivial, personally worked on, and discussed by its creator. They
  prohibit soliciting votes or comments. Source:
  https://news.ycombinator.com/showhn.html.

No posting-time recommendation, audience-size estimate, expected conversion
rate, or permission claim in this plan is based on a verified measurement.
Do not add such numbers without a current source.

## Publication sequence

### Foundation

Publish the landing pages, quick start, screenshots, and demo. Enable
Discussions and the device-report form. Confirm that a logged-out visitor can
reach every public link. Prepare answers to the security and compatibility
questions in the FAQ before inviting traffic.

### First external feedback

Post in the approved NetBox channel and the current r/selfhosted megathread.
Keep the maintainer available for responses. Record broken steps and concrete
questions, then improve the quick start before expanding outreach.

### Hardware and integration evidence

Publish a NetBox walkthrough and, when available, exact physical-device test
reports with model, firmware, controller version, and recovery precautions.
Do not use one successful model to claim support for a family.

### Broader technical launch

Submit Show HN when the maintainer can respond for several hours and a new
user can complete the evaluation without private assistance. Share the
interoperability article with technically relevant communities only when its
content, rather than its promotional value, fits their rules.

## Moderator-request rules

- Identify yourself as the author or maintainer.
- Link the project and state the open-source license.
- Explain why the specific audience would find it useful.
- Mention the demo and the request for technical evaluation.
- Ask whether a standalone post is allowed, which channel or flair to use,
  and whether a megathread is required.
- Accept a no or no response. Do not repost around a moderation decision.

## Response practice

Answer with observed behavior, exact versions, and links to documentation.
Distinguish "tested", "implemented but not tested on your hardware", and "out
of scope". Move bug reports into reproducible issues. Never solicit raw
captures, credentials, private addresses, or customer data in a public
thread. Use private vulnerability reporting for suspected security issues.

Do not ask for upvotes, run coordinated promotion, use multiple accounts, or
copy the same announcement into unrelated communities. A small number of
complete evaluation reports is more valuable than a large number of views.
