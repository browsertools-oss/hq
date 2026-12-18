# n8n samples

Import in n8n: Workflows > Import from file. Then attach your own Google credentials to the Sheets and Gmail nodes and replace the PASTE_ values. Not yet imported into a live n8n by us (written 12-17-2026); test each on a scratch instance before the first order uses it.

- form-to-sheet-to-email.json: a form posts to a webhook, fields are cleaned, rows without an email are dropped, the row goes to a "Leads" sheet (its first row holds the headers name, email, message, received), and the sender gets a short reply.
- error-alert.json: set it as the Error Workflow in each workflow's settings; it emails the workflow name, the failed node and a link to the run.
