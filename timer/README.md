# Outside timer (free, about 5 minutes, done once by the owner)

Never put the key in this repo, in a file or in a chat. This repo is public.

1. GitHub: your picture > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token.
   - Name: `site timer`. Expiration: the longest you are happy with (note the date).
   - Repository access: **Only select repositories** > `elegant-life-site`.
   - Permissions > Repository permissions > **Actions: Read and write**. Nothing else.
   - Generate, then copy the key.
2. Cloudflare dashboard: Workers & Pages > Create > Worker. Name it `site-timer`, then Deploy.
3. Edit code: delete everything, paste `worker.mjs`, then Deploy.
4. Worker > Settings > Variables and Secrets > Add. Type **Secret**, name `GH_TOKEN`, value: the key.
5. Worker > Settings > Triggers > Cron Triggers > Add: `0 */6 * * *` (every 6 hours, UTC).

Check: after the next slot, the Actions list on GitHub shows a new run of "Update site from Pinterest" made by you.
If the key expires, the Worker's logs show "GitHub refused the start: 401". Make a new key and replace the secret.
