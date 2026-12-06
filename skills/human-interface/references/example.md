# Optional small example

This fictional example illustrates a starting point, not a factual claim or required structure. Adapt it from actual repository evidence; do not ask the user to fill fields or add tools merely to match it.

## Human HTML information layout

Useful inside an existing static report when readers need a clear finding, limitation, evidence, and next action. This semantic fragment needs no script or server; keep the surrounding page's existing design. The example deliberately records absent evidence rather than pretending to be live telemetry.

```html
<main>
  <h1>Storm-to-coast arrival comparison</h1>
  <p>Compare predicted wave arrival times with station observations.</p>
  <section aria-labelledby="result">
    <h2 id="result">No comparison available yet</h2>
    <p>No observation file has been imported. Prediction accuracy is unknown.</p>
    <p>Source observation time: unavailable.</p>
  </section>
  <details>
    <summary>Model scope and evidence</summary>
    <p>The propagation model estimates arrival timing. It does not estimate coastal flooding.</p>
  </details>
  <a href="import.html">Import station observations</a>
</main>
```

Adapt the state and destination to actual content. Omit status or time when irrelevant; never invent counts, timestamps, progress, or backend behavior to fill a layout. Check integrated keyboard access, focus, contrast, and narrow-screen reading. The fragment is an information layout, not a finished accessibility audit.
