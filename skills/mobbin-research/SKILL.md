---
name: mobbin-research
description: Use proactively for design inspiration, how others solve a task, or open design decisions in web and mobile frontend work, even without a Mobbin mention. Covers sites, UI polish, UX flows, design patterns, interaction feedback and motion. Also use for explicit Mobbin tasks. Skip mechanical coding, exact spec implementation and fixes with no design choice.
---

# Mobbin research

Read the brief, existing UI and design system. What must someone notice, do or recover from? Name the decision research could change. Respect fixed requirements, source limits and requests for no research.

## Search by intent, never by identity

Never use app, company or brand names as queries, filters or starting examples. For brand-led briefs, extract the requested qualities from the brief or supplied material and keep them as constraints. If a named-source-only restriction rules out discovery, flag the conflict instead of substituting other sources.

Strip names and private details. Translate the job from any language into short English searches, one concept at a time.

- **Job and journey:** verb + object, then the state before or after it. “Termin verschieben” → `reschedule`, `change date`, `no availability`.
- **Mechanism:** try professional synonyms and adjacent patterns. For changing many items, compare `bulk actions`, `multi-select` and `selection toolbar`.
- **Microcopy:** search for words a person would actually see, like `Try again` or `Undo`, not “error recovery”.
- **Look and motion:** translate adjectives into observable properties. “Calmer” might mean fewer competing actions, more whitespace or less travel. Try `minimal`, `fade` or `progressive disclosure` separately. Inspect what search cannot express.

These are probes, not guaranteed filter names. Choose the angles that test different answers to the decision.

## Follow live results

Use Ardia CLI in a new tab. Replace the sample query and platform for the task. If sign-in is required, ask the user to sign in at https://mobbin.com in Ardia and wait. Never borrow another browser session, copy credentials or upload private material.

```sh
ardia browse script --close <<'JS'
return await withTab('https://mobbin.com/discover/apps/web/latest', async p => {
  await p.getByRole('button', {name:'Filter', exact:true}).click()
  await p.getByRole('combobox').fill('reschedule')
  return await snapshot(p, {interactive:true})
})
JS
```

For interactive exploration use `ardia repl` with `const p = await openTab(url)`. Use fresh snapshot refs with `await p.click('@e5')` (replace the example ref). Close your tab with `await closeTab(p)`. Use `ardia guide script` for locator and screenshot options.

Read the suggestion type before selecting it. Check the active platform, filters and actual matches. Ignore named product suggestions. A broad Scheduling flow can cover creating a series rather than moving an appointment.

- **Apps (Web or iOS):** use Flows for tasks, Screens for states, UI Elements for controls, Text in Screenshot for visible phrases and Animations for motion. Use categories for context.
- **Sites:** compare whole pages, sections and styles. Check how a section leads to the next action.
- **Saved and Community:** explore relevant collections. For explicit workspace, sharing, export or integration tasks, inspect controls and permissions first. Research does not authorize saving, publishing or inviting.

## Test competing approaches

1. Start with the job. Refine noisy results by state or mechanism. For sparse results, remove one constraint, try a synonym or cross domains while preserving the decision and stakes (e.g. reserving a seat vs a time slot).
2. Compare independent approaches across searches. Count repeated captures once. For visual decisions, inspect variants in relevant contexts. For interactions, trace the sequence in Screens or Prototype, including failure and recovery where relevant. Seek a counterexample that challenges your preference.
3. Rank by task fit and observed evidence, not popularity. Stop when new searches no longer change the decision or accessible evidence runs out. Report gaps rather than treating missing results as proof.

## Inspect motion, not the poster

Play the relevant clip at normal speed to see what triggers feedback and what stays anchored. Replay slowly. Some clips loop, so don't wait for `ended`. In the detail tab, select the visible player, then sample the transition in `ardia repl`:

```js
const video = p.locator('video') // narrow if there are multiple players
const duration = await video.evaluate(async v => {
  v.muted = true; await v.play(); v.pause(); return v.duration
})
for (const t of [0.1, duration / 2, duration - 0.1]) {
  const time = await video.evaluate(async (v, t) => {
    await new Promise(resolve => {
      v.addEventListener('seeked', resolve, {once: true})
      v.currentTime = t
    })
    return v.currentTime
  }, t)
  log(time, (await video.screenshot({inline: false})).path)
}
```

Open the images in order. Replace the sample times with closer points around onset, overlap and settling. For frame precision use `requestVideoFrameCallback` during playback and record `metadata.mediaTime`. Report ranges at the observed resolution, not exact easing curves or app latency. If playback fails, try the visible controls; label still-only evidence and leave timing unknown. Remove temporary captures.

## Apply the evidence

Cite verified detail links discovered during this search. Reopen each to confirm the example, not a results page or media URL. Pair observations with trade-offs and a recommendation. Separate inference from what you saw. A common pattern is not proof of usability.

Adapt the principle with the product's own voice, components, tokens and assets. Check narrow and wide layouts, keyboard and focus, contrast, reduced motion, loading, empty, error, retry and undo where relevant. For advice, stop at the recommendation. For implementation, verify the result in the target product.
