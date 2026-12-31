---
name: mobbin-research
description: Use proactively when designing or improving web or mobile UI, even without a Mobbin mention. Research real products for frontend design, landing pages, visual polish, UX flows, design patterns, interaction feedback and motion. Also use for any explicit Mobbin task. Skip mechanical coding, exact spec implementation and bug fixes with no design choice.
---

# Mobbin research

Identify the open design decision before searching. Read the brief, existing UI and design system. What must the person notice, do or recover from? Keep fixed requirements fixed. Respect requests for no research or specific sources.

## Find comparable products

Use the Ardia CLI in a new tab. If sign-in is required, ask the user to sign in at https://mobbin.com in Ardia and wait. Never borrow another browser session or copy credentials. Use generic search terms, not confidential copy or screenshots.

```sh
ardia browse script --close <<'JS'
return await withTab('https://mobbin.com/discover/apps/web/latest', async p => {
  await p.getByRole('button', {name:'Filter', exact:true}).click()
  await p.getByRole('combobox').fill('onboarding')
  return await snapshot(p, {interactive:true})
})
JS
```

For interactive exploration use `ardia repl` with `const p = await openTab(url)`. Use fresh snapshot refs with `await p.click('@e5')` (replace the example ref). Close your tab with `await closeTab(p)`. Use `ardia guide script` for locator and screenshot options.

- **Apps:** choose Web for software or iOS for native patterns. Search by app or category, Screens for a state, UI Elements for a control, Flows for a task, Text in Screenshot for a phrase. Try a verb like “Filtering & Sorting” instead of a component name. Use Animations for motion.
- **Sites:** compare whole pages or narrow by category, section (Hero, Pricing, Social Proof) and style (Minimal, Motion, Scroll Effects). Check how the section connects to the next action.
- **Saved and Community:** use collections for curated examples. For explicit workspace, sharing, export or integration requests, inspect the available controls and permissions first. Research alone does not authorize saving, publishing or inviting.

For example, select Onboarding under Flows, not a matching app name. In [Dovetail onboarding](https://mobbin.com/flows/61e2abb4-bbe8-417a-aa7a-5a3aaf821b49), use Screens to compare steps and Prototype to follow the sequence.

Check active filters and results. Widen one constraint if results are thin. Open contrasting examples, not just popular thumbnails. Inspect the preceding action and next state. Use the detail URL or Copy link, not a search URL or media address. Verify each link opens the intended example.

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

Example: in [Avec](https://mobbin.com/screens/dc4f2287-3c52-4dcf-b717-36ecf3f0b1af), the outgoing card is still moving at 1.975 s while the next message is already visible. Keep the action row stable during dismissal; the card tilt and green fill are optional.

## Apply the evidence

Link each useful example to an observation and a decision. Explain why one approach fits better, including what not to borrow. Keep research proportional to the request. Stop when the decision is supported.

Adapt the principle with the product's own voice, components, tokens and assets. Check narrow and wide layouts, keyboard and focus, contrast, reduced motion, loading, empty, error, retry and undo where relevant. Distinguish your proposed recovery from behavior you actually saw. For advice, stop at the recommendation. For implementation, verify the changed interaction in the target product.
