# Connect Grok (xAI) to VARTA through GitHub Actions

This integration is deliberately read-only. Grok reads a bounded set of public project
documentation and produces a research brief as a GitHub Actions artifact. It does not
push commits, open pull requests, edit files, or deploy the website.

## 1. Add the API key as a repository secret

1. Open https://github.com/ashubagri/Varta
2. Select **Settings** → **Secrets and variables** → **Actions**.
3. Under **Repository secrets**, select **New repository secret**.
4. Set the name to exactly `XAI_API_KEY`.
5. Paste the xAI API key into the value field and save.

Never paste the key into chat, a workflow file, a commit, an issue, or a log.
If the key has ever been exposed, revoke it in the xAI console and create a replacement.

## 2. Optional model override

The workflow discovers the Grok models available to the key through xAI's
`GET /v1/models` endpoint and prefers a model whose ID contains `grok` and `fast`.
To pin a model, add a repository Actions variable named `XAI_MODEL` with an exact
model ID available to your key. Do not put the API key in a variable.

## 3. Run and inspect

1. Open the repository's **Actions** tab.
2. Select **VARTA Grok Research Agent**.
3. Select **Run workflow** and confirm the `main` branch.
4. Open the completed run and download the `varta-grok-research-<run-id>` artifact.

The workflow is manual-only. It will not make paid API calls on a schedule. Run it
only when you have deliberately chosen to use xAI API credits and configured the
`XAI_API_KEY` repository secret. A missing secret causes a visible failure.

## Security boundaries

- Workflow token has `contents: read` only.
- Checkout does not persist Git credentials.
- API key is passed only as an environment variable to the Python process.
- The script never prints the key or HTTP response body on errors.
- Only selected Markdown and workflow text is sent to xAI; Python source, CSVs, databases,
  and files that appear to contain personal/shareholder records are excluded.
- Grok output is an artifact, not an automatically trusted source or a code change.
- Verify every official-source citation and data claim before using it in VARTA.

## Official documentation

- xAI API: https://api.x.ai/docs/
- xAI models endpoint: https://api.x.ai/docs/#tag/Models
- GitHub Actions secrets: https://docs.github.com/en/actions/concepts/security/secrets
- Using secrets in workflows: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets
