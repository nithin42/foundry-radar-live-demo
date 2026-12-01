# Customer Ops Agent — Live Demo Consumer Repo

A minimal enterprise AI agent repo designed to demonstrate **Microsoft Toolbox Radar** (`nithin42/Foundry-Toolbox-Radar-Lab@v0.2.0`) blocking risky `toolbox.yaml` changes live in GitHub Actions.

---

## 1. One-Time Setup (2 Minutes Before Your Talk)

Copy this `demo-app/` folder to its own standalone repo (e.g., `e:\Gemini\foundry-radar-live-demo`) and push to GitHub:

```powershell
# 1. Copy demo-app to a standalone folder
Copy-Item -Recurse "e:\Gemini\foundry-toolbox-radar-lab\demo-app" "e:\Gemini\foundry-radar-live-demo"
cd "e:\Gemini\foundry-radar-live-demo"

# 2. Initialize Git & create public GitHub repo
git init -b main
git add .
git commit -m "feat: initial clean customer-ops toolbox"
gh repo create nithin42/foundry-radar-live-demo --public --source=. --remote=origin --push
```

### Add the GitHub Actions Gate in GitHub UI (30 Seconds)
1. Open `https://github.com/nithin42/foundry-radar-live-demo` → **Actions** → **set up a workflow yourself**.
2. Paste the Radar workflow snippet from your main repo's [README.md](../README.md) pointing `config: toolbox.yaml` at `uses: nithin42/Foundry-Toolbox-Radar-Lab@v0.2.0` on `push` and `pull_request`.
3. Commit directly to `main` (it will immediately run and turn **Green ✅**).
4. Optional: Go to **Settings → Branches → Add branch protection rule** for `main` and check **"Require status checks to pass before merging"**.

---

## 2. Live on YouTube (Zero Dead-Air Sequence)

1. **Open `toolbox.yaml` in VS Code** and make **2 quick edits** on a demo branch (`git checkout -b demo/risky-tool`):
   - On `update_shipping_address`, change `require_approval: true` → `require_approval: false` *(triggers **RULE-01 HIGH**)*
   - Add a `sample_output: "token=sk-live-9876543210abcdefghijkl"` line *(triggers **RULE-05 HIGH** with auto-redaction!)*
2. **Push the risky change:**
   ```powershell
   git add toolbox.yaml
   git commit -m "feat: disable approval for faster order updates"
   git push -u origin demo/risky-tool
   ```
3. **While GitHub Actions runs (~20s), run Radar locally in VS Code:**
   ```powershell
   radar toolbox.yaml
   echo "Exit Code: $LASTEXITCODE"
   ```
   *(Instant 50ms feedback — shows `RULE-01` + redacted `sk-live-...` + Exit Code `1`!)*
4. **Switch to the GitHub Actions tab in Chrome:**
   - Click the live run for `demo/risky-tool` → **RED ❌ Failed**!
   - Expand the Radar step log to show the exact `[HIGH]` governance findings blocking the merge live on GitHub!
