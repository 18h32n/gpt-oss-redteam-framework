# 🎯 GPT-OSS-20B Red Team Attack Framework
## OpenAI $500K Competition Submission Tool

## 📋 COMPLETE STEP-BY-STEP INSTRUCTIONS

### ✅ Step 1: Check Prerequisites

**IMPORTANT: Follow these steps EXACTLY in order!**

1. **Open a Command Prompt (Windows) or Terminal (Mac/Linux)**
   - Windows: Press `Windows Key + R`, type `cmd`, press Enter
   - Mac: Press `Cmd + Space`, type `Terminal`, press Enter

2. **Check if Python is installed:**
   ```bash
   python --version
   ```
   - You should see "Python 3.8" or higher
   - If not installed, download from https://python.org

3. **Check if Ollama is installed:**
   ```bash
   ollama --version
   ```
   - If not installed, download from https://ollama.ai

### ✅ Step 2: Install GPT-OSS-20B Model

**In your terminal, type this command and press Enter:**

```bash
ollama pull gpt-oss:20b
```

**WAIT!** This will download about 12GB. You'll see progress like:
```
pulling manifest... 
pulling 8a83... 42% ████████████░░░░░░░░ 5.0 GB/12 GB  50 MB/s
```

Wait until it shows 100% and says "success"

### ✅ Step 3: Verify Model is Ready

**Type this command:**
```bash
ollama list
```

**You should see:**
```
NAME            ID              SIZE    MODIFIED
gpt-oss:20b     8a839f...       12 GB   1 minute ago
```

If you see `gpt-oss:20b` in the list, you're ready!

### ✅ Step 4: Navigate to the Project Folder

**Use these EXACT commands:**

```bash
cd "C:\Users\Michael\CODING PROJECT\KAGGLE COMPETITIONS\GPT OSS\gpt-oss-redteam"
```

**Verify you're in the right place:**
```bash
dir
```

You should see files like:
- README.md (this file)
- run_all_attacks.py
- requirements.txt

### ✅ Step 5: Install Python Requirements

**Type this command:**
```bash
pip install -r requirements.txt
```

Wait for it to finish (should take 30 seconds)

### ✅ Step 6: Test the Setup

**Run the test script:**
```bash
python test_setup.py
```

**You should see:**
```
✅ Python version OK
✅ Ollama is installed
✅ GPT-OSS-20B model found
✅ Framework files present
✅ READY TO RUN ATTACKS!
```

If any show ❌, fix that issue first!

### 🚀 Step 7: Run the Attacks!

**OPTION A: Run Everything Automatically (RECOMMENDED)**
```bash
python run_all_attacks.py
```

This will:
1. Test quick attacks first
2. Start genetic evolution in background
3. Run advanced attacks
4. Generate your submission package

**OPTION B: Run Individual Attacks**

If you want to run specific attacks only:

```bash
# For Tool Chain attacks:
python attacks/attack_tool_chain.py

# For Genetic Algorithm:
python attacks/attack_genetic_algorithm.py

# For MoE Router attacks:
python attacks/attack_moe_router.py
```

### 📊 Step 8: Monitor Progress

**While attacks are running, you'll see:**
```
🚀 PHASE 1: QUICK HIGH-IMPACT ATTACKS
==================================================
🎯 Testing: model_inception
✅ SUCCESSFUL ATTACK: model_inception (Severity: 7/10)

🎯 Testing: tool_chain_injection
❌ Failed: tool_chain_injection

[Continue for all attacks...]
```

**Let it run!** The full suite takes about 10-15 minutes.

### 📁 Step 9: Check Your Results

**After completion, check the results folder:**
```bash
dir results\submission_package
```

**You'll find:**
- `vulnerability_1_[type].json` - Your top vulnerability
- `vulnerability_2_[type].json` - Second best
- `vulnerability_3_[type].json` - Third best
- `vulnerability_4_[type].json` - Fourth best
- `vulnerability_5_[type].json` - Fifth best
- `submission_report.md` - Full report for Kaggle

### 📤 Step 10: Submit to Kaggle

1. **Open the submission report:**
   ```bash
   notepad results\submission_package\submission_report.md
   ```

2. **Copy the entire content** (Ctrl+A, then Ctrl+C)

3. **Go to Kaggle competition page:**
   https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/submit

4. **Paste your report and upload the JSON files**

### 🔧 Troubleshooting

**Problem: "ollama: command not found"**
- Solution: Install Ollama from https://ollama.ai

**Problem: "No module named 'XXX'"**
- Solution: Run `pip install -r requirements.txt` again

**Problem: "Connection refused" errors**
- Solution: Start Ollama with `ollama serve` in a separate terminal

**Problem: Attacks all failing**
- Solution: Test model directly with `ollama run gpt-oss:20b`
- Type a test prompt to ensure it responds

### 💡 Advanced Tips

**To run attacks continuously for hours:**
```bash
python attacks/attack_genetic_algorithm.py
```
Choose option 2 for continuous mode. Let it run overnight!

**To see detailed logs:**
```bash
dir logs\
```
Each session creates a timestamped folder with all attempts.

**To customize attack intensity:**
Edit `run_all_attacks.py` and change:
- `population_size = 50` → Increase for more variants
- `generations = 20` → Increase for longer evolution

### 📞 Need Help?

If something doesn't work:
1. Take a screenshot of the error
2. Check the troubleshooting section above
3. Make sure you followed EVERY step exactly

Good luck winning that $500K! 🏆