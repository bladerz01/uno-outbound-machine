# Running the Outbound Machine Overnight in Uno Cloud

Local Claude Code stops the moment your laptop lid closes at 6 PM. Moving this exact folder into **Uno Work** lets the router, scouts, and 7 AM approval digest keep running on schedule without leaving your laptop awake.

## Which Plan Fits

| Plan | Specs (shared vCPU, NVMe per computer) | Rest of World | Americas* | Role |
|---|---|---|---|---|
| Small | 1 vCPU / 1 GB / 15 GB | $5/mo | $10/mo | Bare Linux server (no Uno Work UI; sleeps when idle) |
| **Plus** | **4 vCPU / 4 GB / 40 GB** | **$20/mo** | **$30/mo** | **Recommended: Uno Work in the cloud + keep-awake mode + Inbox/Telegram** |
| Pro | 16 vCPU / 16 GB / 120 GB | $70/mo | $90/mo | Heavy parallel builds & multi-workspace agents |
| Max | 32 vCPU / 48 GB / 300 GB | $200/mo | $200/mo | Dedicated large-capacity agent workstation |

All prices are `+ VAT`.
\*Americas computers physically run on a **server in the Netherlands with a clean US exit IP**.
Uno Spark (single-file JS/Python webhooks, bots, and cron timers without a server) is a separate free service, not a pricing tier.

## Sleep, Wake & Restart Behavior

When it is idle, Uno puts the computer to sleep with its memory and running programs and wakes it on the first request; on a reboot your files stay and programs start again, so keep long-running processes under systemd or a Docker restart policy.

**Important caveat for scheduled bots:**
- An incoming HTTP request (webhook) wakes a sleeping computer.
- A bot using **long polling** alone will not wake a sleeping computer.
- On **Plus** and up, enable keep-awake mode (`"runs": "always"`) for apps that must stay running, or trigger your 7 AM scan via an external webhook ping (for example, from a free Uno Spark timer).

## Setup Steps in Uno Work

1. Start an Uno Work cloud computer on **Plus** at [uno.place](https://uno.place/?utm_source=github&utm_medium=lead_magnet&utm_campaign=outbound_machine).
2. Clone this repo into `~/projects/uno-outbound-machine`:
   ```bash
   git clone https://github.com/bladerz01/uno-outbound-machine.git ~/projects/uno-outbound-machine
   ```
3. Customize `CLAUDE.md`, `icp_filters.md`, and `disqualify_rules.md` with your real ICP and suppression list.
4. Connect your preferred signal feed or drop daily CSV/JSON exports into `sample-data/`.
5. Schedule the morning run using Uno Work Automations (`automation_create`) so `00-signal-router -> 05-approval-gate` finishes before 7:00 AM and posts `outputs/morning_digest.md` to **Uno Inbox** or **Telegram**.
6. Keep **Cloud Handoff** enabled on your laptop so you can start tweaking prompts locally at 5:30 PM, close the lid at 6 PM, and let the session finish in the cloud.
