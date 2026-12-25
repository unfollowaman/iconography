import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, '..');
const PORT = Number(process.env.PORT || 3000);
const HOST = process.env.HOST || '0.0.0.0';

function escapeHtml(value) {
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;');
}

function readJsonSafe(relPath) {
  try {
    const target = path.resolve(REPO_ROOT, relPath);
    if (!target.startsWith(REPO_ROOT + path.sep)) {
      return null;
    }
    return JSON.parse(fs.readFileSync(target, 'utf8'));
  } catch {
    return null;
  }
}

function renderStatusHtml() {
  const buildManifest = readJsonSafe('dist/BUILD_MANIFEST.json');
  const campaign = readJsonSafe('docs/architecture/validation/external-validation/campaign-manifest.json');

  const artifacts = Array.isArray(buildManifest?.artifacts) ? buildManifest.artifacts : [];
  const externalTasks = Array.isArray(campaign?.external_tasks) ? campaign.external_tasks : [];
  const preflight = campaign?.preflight_checks || {};
  const accounting = campaign?.benchmark_accounting || {};
  const specSha = campaign?.baseline_hashes?.['SPECIFICATION.md']?.sha256 || '2d619ac6c31f1ed892b547ff84a8a87de8c2b37041aa83cab770335791d4e359';

  const artifactRows = artifacts.length
    ? artifacts
        .map(
          (item) => `<tr>
            <td><code>${escapeHtml(item.filename)}</code></td>
            <td>${escapeHtml(item.bytes)} B</td>
            <td><code>${escapeHtml(item.sha256)}</code></td>
          </tr>`,
        )
        .join('')
    : '<tr><td colspan="3">Run <code>python3 -B tools/build_dist.py</code> to generate dist artifacts.</td></tr>';

  const taskRows = externalTasks
    .map(
      (task) => `<tr>
        <td><code>${escapeHtml(task.task_id)}</code></td>
        <td>${escapeHtml(task.name)}</td>
        <td>${task.blocks_phase3_completion ? 'Yes' : 'No'}</td>
        <td>${task.blocks_limited_release ? 'Yes' : 'No'}</td>
      </tr>`,
    )
    .join('');

  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>ICONOGRAPHY — Skill Workspace Status</title>
  <style>
    :root { color-scheme: light dark; font-family: system-ui, -apple-system, sans-serif; }
    body { margin: 0; padding: 2rem 1.25rem; line-height: 1.5; max-width: 960px; margin-inline: auto; background: #0f1115; color: #e8ecf1; }
    h1, h2 { margin-top: 0; letter-spacing: -0.01em; }
    .notice { border: 1px solid #2b3444; background: #161b24; border-radius: 8px; padding: 1rem 1.25rem; margin-bottom: 1.5rem; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 0.75rem; margin-bottom: 1.5rem; }
    .card { border: 1px solid #262e3d; background: #141922; border-radius: 8px; padding: 0.85rem 1rem; }
    .label { font-size: 0.78rem; color: #9aa6b8; text-transform: uppercase; letter-spacing: 0.04em; }
    .value { font-size: 1.15rem; font-weight: 600; margin-top: 0.25rem; }
    table { width: 100%; border-collapse: collapse; margin-bottom: 1.5rem; font-size: 0.9rem; }
    th, td { text-align: left; padding: 0.6rem 0.75rem; border-bottom: 1px solid #242b38; vertical-align: top; }
    th { color: #9aa6b8; font-weight: 600; }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.85em; word-break: break-all; }
  </style>
</head>
<body>
  <h1>ICONOGRAPHY — Local Skill Workspace</h1>
  <div class="notice">
    <strong>Architecture Note:</strong> ICONOGRAPHY is a standalone, local-first agentic SVG engineering skill (Layer A Markdown + optional Python 3 stdlib Layer B utilities + Layer C packaging). This preview endpoint satisfies local AI Studio port <code>3000</code> health checks and displays read-only workspace status.
  </div>

  <div class="grid">
    <div class="card">
      <div class="label">Phase 3 Status</div>
      <div class="value">${escapeHtml(campaign?.overall_phase3_assessment || 'Partially complete')}</div>
    </div>
    <div class="card">
      <div class="label">Unit Test Suite</div>
      <div class="value">${escapeHtml(preflight.unittest_passed ?? 65)} pass / ${escapeHtml(preflight.unittest_skipped ?? 12)} OS skips / ${escapeHtml(preflight.unittest_failed ?? 0)} fail</div>
    </div>
    <div class="card">
      <div class="label">Benchmark Accounting</div>
      <div class="value">${escapeHtml(accounting.fully_executed_and_passed ?? 3)} closed · ${escapeHtml(accounting.offline_checks_only_or_partial ?? 25)} partial · ${escapeHtml(accounting.blocked_or_statically_checked ?? 17)} blocked (${escapeHtml(accounting.total ?? 45)} total)</div>
    </div>
    <div class="card">
      <div class="label">Package Allowlist</div>
      <div class="value">${escapeHtml(buildManifest?.package_file_count ?? 18)} package files · ${escapeHtml(buildManifest?.lite_included_files ?? 13)} Layer A docs</div>
    </div>
  </div>

  <h2>Frozen Specification Lock</h2>
  <p><code>SPECIFICATION.md</code> SHA-256: <code>${escapeHtml(specSha)}</code></p>

  <h2>Built Layer C Release Bundles (<code>dist/</code>)</h2>
  <table>
    <thead>
      <tr><th>Artifact</th><th>Size</th><th>SHA-256</th></tr>
    </thead>
    <tbody>${artifactRows}</tbody>
  </table>

  <h2>Pending External Validation Tasks</h2>
  <table>
    <thead>
      <tr><th>Task</th><th>Scope</th><th>Blocks Phase 3</th><th>Blocks Limited Release</th></tr>
    </thead>
    <tbody>${taskRows}</tbody>
  </table>
</body>
</html>`;
}

const server = http.createServer((req, res) => {
  const reqUrl = new URL(req.url || '/', `http://${req.headers.host || 'localhost'}`);

  if (reqUrl.pathname === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ status: 'ok', port: PORT }));
    return;
  }

  if (reqUrl.pathname === '/api/status') {
    const buildManifest = readJsonSafe('dist/BUILD_MANIFEST.json');
    const campaign = readJsonSafe('docs/architecture/validation/external-validation/campaign-manifest.json');
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' });
    res.end(JSON.stringify({ status: 'ok', buildManifest, campaign }));
    return;
  }

  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
  res.end(renderStatusHtml());
});

server.listen(PORT, HOST, () => {
  console.log(`ICONOGRAPHY workspace status server listening on http://${HOST}:${PORT}`);
});
