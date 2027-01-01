# "Limit nudge" · exported from n8n on 7 January 2027

Owner in n8n: jamie@pusula.example (intern, last day 31 December 2026). Active: yes. Error workflow: not set. Credentials: Jamie's HubSpot login, Jamie's Gmail.

1. **HubSpot Trigger** - contact property changed: `usage_percent` or `last_nudge`
2. **IF** - `usage_percent` greater than 80 and `plan` is not "Enterprise"
3. **OpenAI** - prompt: "Write a friendly mail to {{firstname}} at {{company}}. They have used {{usage_percent}}% of their {{plan}} plan. Convince them to upgrade to Business. You can offer up to 20% off if they upgrade this week. Use what they wrote in {{last_ticket}}."
4. **Gmail - send** - to {{email}}, from jamie@pusula.example, subject "You're growing fast!"
5. **HubSpot - update contact** - `last_nudge` = now, `lead_status` = "Nudged"

Settings: retry on fail: off. Save execution progress: off. Timezone: America/New_York.
