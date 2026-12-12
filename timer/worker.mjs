// Outside timer: a Cloudflare Worker that presses "Run workflow" for the site robot.
// GitHub's own timer is often late or skips. Setup steps: timer/README.md.
// The key lives only in the Worker's secret GH_TOKEN, never in this file or repo.

const URL_RUN = "https://api.github.com/repos/muhammadaamirrao751/elegant-life-site/actions/workflows/update.yml/dispatches";

export async function start(env, send = fetch) {
  if (!env.GH_TOKEN) throw new Error("Secret GH_TOKEN is not set");
  const res = await send(URL_RUN, {
    method: "POST",
    headers: {
      Authorization: "Bearer " + env.GH_TOKEN,
      Accept: "application/vnd.github+json",
      "User-Agent": "site-timer",
    },
    body: JSON.stringify({ ref: "main" }),
  });
  if (!res.ok) throw new Error("GitHub refused the start: " + res.status + " " + (await res.text()));
}

export default {
  async scheduled(controller, env) {
    await start(env);
  },
};
