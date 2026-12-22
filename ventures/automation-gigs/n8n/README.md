# n8n samples

Import in n8n: Workflows > Import from file. Then attach your own Google credentials to the Sheets and Gmail nodes and replace the PASTE_ values. Not yet imported into a live n8n by us (written 12-17-2026); test each on a scratch instance before the first order uses it.

- form-to-sheet-to-email.json: a form posts to a webhook, fields are cleaned, rows without an email are dropped, the row goes to a "Leads" sheet (its first row holds the headers name, email, message, received), and the sender gets a short reply.
- error-alert.json: set it as the Error Workflow in each workflow's settings; it emails the workflow name, the failed node and a link to the run.
- zap-shadow-run.json (added 12-21-2026): the migration starter. The Zap being moved gets one extra POST step to this workflow, which logs every run to a "Parity log" sheet (received_at, zap, payload). Build the n8n version alongside, compare a week of rows, then switch. It is our side-by-side cutover in one file. Head of growth found 0 "zapier to n8n" migration templates among n8n's 14,431 library templates on 12-21, so this is also the free Creator Hub template to publish first, with the creator link pointing at the migration gig (needs the owner's Creator Hub account; not asked yet).
