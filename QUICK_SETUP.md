# 🚀 Quick Setup Guide for Non-Programmers

This guide will help you get the AI calling platform running in **under 10 minutes**, even if you've never programmed before!

---

## ✅ Step 1: Install Python (5 minutes)

### Windows:
1. Go to https://www.python.org/downloads/
2. Click **"Download Python 3.11"** (big yellow button)
3. Run the installer
4. **✅ CHECK THE BOX**: "Add Python to PATH" (very important!)
5. Click "Install Now"
6. Wait for installation to complete

### Mac:
1. Open Terminal (press Cmd+Space, type "Terminal")
2. Copy and paste this command:
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
3. Then run:
   ```bash
   brew install python@3.11
   ```

### Verify Installation:
Open Command Prompt (Windows) or Terminal (Mac) and type:
```bash
python --version
```
You should see: `Python 3.11.x` or similar.

---

## 📥 Step 2: Download the Code (1 minute)

1. Click the green **"Code"** button on GitHub
2. Click **"Download ZIP"**
3. Extract the ZIP file to your Desktop or Documents folder
4. Remember where you extracted it!

---

## 🔧 Step 3: Install Requirements (2 minutes)

1. **Open Command Prompt/Terminal**:
   - Windows: Press `Win+R`, type `cmd`, press Enter
   - Mac: Press `Cmd+Space`, type "Terminal", press Enter

2. **Navigate to the folder**:
   ```bash
   cd path/to/extracted/folder
   ```
   Example (Windows):
   ```bash
   cd C:\Users\YourName\Desktop\securevoice-ai
   ```
   Example (Mac):
   ```bash
   cd ~/Desktop/securevoice-ai
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   Wait for it to finish (about 2 minutes).

---

## ▶️ Step 4: Start the Application (30 seconds)

Still in Command Prompt/Terminal, run:
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:8000
* Running on http://192.168.x.x:8000
```

**✅ SUCCESS!** The app is running!

---

## 🌐 Step 5: Open in Browser (10 seconds)

1. Open your web browser (Chrome, Firefox, Safari, Edge)
2. Go to: **http://localhost:8000**
3. You should see the login page!

---

## 🔑 Step 6: Create Account (1 minute)

1. Click **"Register"** link
2. Choose a username (example: `admin`)
3. Choose a password (example: `SecurePass123!`)
4. Click **"Register"**
5. You'll be redirected to login
6. Enter your username and password
7. Click **"Login"**

**🎉 You're in!**

---

## ⚙️ Step 7: Configure Settings (3 minutes)

### 7A: Enter API Keys

1. Click **"Settings"** tab (top navigation)
2. Scroll to **"🔐 API Keys & Credentials"** section
3. Enter your API keys:

   **OpenAI** (Required):
   - Go to https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Copy and paste into OpenAI field

   **Twilio** (Required for calling):
   - Go to https://console.twilio.com
   - Copy Account SID → paste into Twilio SID field
   - Copy Auth Token → paste into Twilio Auth Token field
   - Copy Phone Number → paste into Twilio Phone field (format: +1234567890)

   **Google/Anthropic/ElevenLabs** (Optional):
   - Only needed if you want to use these services
   - Can skip for now

4. Click **"Save Credentials"** button
5. Wait for green checkmark: ✅ "Credentials saved!"

### 7B: Test Connections

1. Click **"Test Connection"** button (same section)
2. Wait 5-10 seconds
3. You should see:
   - ✅ "OpenAI: Connected"
   - ✅ "Twilio: Connected"
   - Or ❌ errors if keys are wrong

### 7C: Choose Models (Optional)

1. Scroll to **"🤖 AI Model Selection"** section
2. Choose your preferences:
   - **LLM Model**: GPT-4o Mini (fastest, cheapest)
   - **Whisper Size**: Base (good balance)
   - **TTS Voice**: Alloy (neutral voice)
   - **Speech Rate**: 1.0x (normal speed)
3. Click **"Save Preferences"**
4. Click **"Apply Changes"** to activate

---

## 🚀 Step 8: Start ngrok Tunnel (1 minute)

For Twilio to reach your computer, you need a public URL:

1. Go to **"Dashboard"** tab
2. Scroll to **"🌐 Internet Tunnel (ngrok)"** section
3. Click **"START TUNNEL"** button
4. Wait 5 seconds
5. You should see: 
   - Status: 🟢 Running
   - URL: `https://abc123.ngrok.io`
6. Click **"COPY URL"** button

---

## 📞 Step 9: Configure Twilio (2 minutes)

1. Open new browser tab
2. Go to https://console.twilio.com/us1/develop/phone-numbers/manage/incoming
3. Click your phone number
4. Scroll to **"Voice Configuration"**
5. Under **"A CALL COMES IN"**:
   - Change to: **Webhook**
   - Paste your ngrok URL + `/voice`
   - Example: `https://abc123.ngrok.io/voice`
   - Method: **HTTP POST**
6. Click **"Save"**

**✅ Twilio configured!**

---

## 🎉 Step 10: Make Your First Call!

1. Go to **"Contacts"** tab
2. Click **"Add Contact"** button
3. Enter:
   - Name: Test User
   - Phone: Your real phone number (format: +1234567890)
4. Click **"Save"**
5. Go to **"Campaigns"** tab
6. Click **"New Campaign"** button
7. Enter:
   - Name: Test Campaign
   - Message: "Hello! This is a test call from my AI assistant."
8. Click **"Create"**
9. Select your contact from the list
10. Click **"START CAMPAIGN"**

**📞 Your phone should ring in 5-10 seconds!**

---

## ✅ Verification Checklist

Before making calls, verify everything is green:

### Dashboard Status Check:
1. Go to **"Dashboard"** tab
2. Look at **"📊 System Status Overview"**
3. All should be green:
   - 🟢 OpenAI: Connected
   - 🟢 Twilio: Connected
   - 🟢 ngrok: Running
   - 🟢 Whisper: Available
   - 🟢 TTS: Available

If anything is red or yellow, click **"Fix Issues"** for help.

---

## ❓ Troubleshooting

### Problem: "pip: command not found"
**Solution**: Python not in PATH. Reinstall Python and check "Add to PATH".

### Problem: "Port 8000 already in use"
**Solution**: Another app is using port 8000. Change port in `config.py`:
```python
PORT = 8001  # Change to 8001 or 8002
```

### Problem: "OpenAI API Error"
**Solution**: 
- Check API key is correct (no spaces)
- Verify you have credits: https://platform.openai.com/account/billing

### Problem: "Twilio Auth Error"
**Solution**:
- Check Account SID and Auth Token are correct
- Make sure phone number format is: +1234567890 (no spaces or dashes)

### Problem: "ngrok won't start"
**Solution**:
- Download ngrok separately: https://ngrok.com/download
- Install it
- Try again

### Problem: "Call not connecting"
**Solution**:
1. Verify ngrok is running (green status)
2. Copy ngrok URL exactly
3. In Twilio webhook, make sure you added `/voice` at the end
4. Check Twilio logs: https://console.twilio.com/us1/monitor/logs/calls

### Problem: "Database locked"
**Solution**:
```bash
# Stop the app (Ctrl+C in terminal)
# Delete database file
rm instance/securevoice.db  # Mac/Linux
del instance\securevoice.db  # Windows
# Restart app
python app.py
```

---

## 💡 Tips for Success

### 1. Keep Terminal Open
Don't close the terminal window where you ran `python app.py`. The app needs to run continuously.

### 2. Use Chrome or Firefox
Some features work best in modern browsers.

### 3. Test Everything First
Before launching a real campaign:
1. Test API keys
2. Check system status (all green)
3. Make one test call to yourself

### 4. ngrok Must Stay Running
If you close the app, restart ngrok tunnel and update Twilio webhook.

### 5. Monitor Costs
- OpenAI charges per API call
- Twilio charges per minute of calling
- Check your bills regularly

---

## 🎯 Next Steps

Once everything is working:

1. **Import Contacts**: Upload CSV file in Contacts tab
2. **Create Campaigns**: Design calling scripts
3. **Set Hours**: Configure calling hours in campaign settings
4. **Monitor Analytics**: View call outcomes in Analytics tab
5. **Adjust Models**: Try different voices/speeds in Settings

---

## 📚 Additional Resources

- **Full Documentation**: See `README.md` for complete features
- **API Reference**: See `API_DOCUMENTATION.md` for all endpoints
- **Phase Docs**: See `PHASE_*.md` files for feature details
- **Changelog**: See `CHANGELOG.md` for version history

---

## 🆘 Getting Help

### Check Status First:
Go to Dashboard → System Status Overview → Look for red/yellow indicators

### Read Error Messages:
The app shows helpful error messages with fix suggestions.

### Common Solutions:
1. Restart the app: Press `Ctrl+C`, then `python app.py`
2. Restart ngrok: Stop and start tunnel in Dashboard
3. Clear browser cache: Hard refresh with `Ctrl+Shift+R`

### Still Stuck?
1. Check GitHub Issues: https://github.com/yourusername/securevoice-ai/issues
2. Create new issue with:
   - What you tried to do
   - Error message (screenshot or copy-paste)
   - System status screenshot
   - Operating system (Windows/Mac)

---

## ✅ Success Checklist

- [ ] Python 3.11+ installed
- [ ] Requirements installed (`pip install -r requirements.txt`)
- [ ] App running (`python app.py`)
- [ ] Account created and logged in
- [ ] OpenAI API key entered and tested
- [ ] Twilio credentials entered and tested
- [ ] Models selected and applied
- [ ] ngrok tunnel started and running
- [ ] Twilio webhook configured with ngrok URL
- [ ] System status all green
- [ ] Test call completed successfully

**🎉 If all checked, you're ready to start calling!**

---

## 📊 Estimated Costs

### OpenAI:
- GPT-4o Mini: $0.15 per 1M input tokens, $0.60 per 1M output
- Whisper: $0.006 per minute
- TTS: $15 per 1M characters
- **Typical call**: $0.05 - $0.15

### Twilio:
- Outbound calls: $0.013 - $0.09 per minute (depends on country)
- Phone number rental: $1.15/month
- **Typical call**: $0.05 - $0.50 per minute

### Total Estimate:
- **Setup**: $0 (free trials available)
- **Per call (5 min)**: $0.30 - $1.00
- **Monthly (100 calls)**: $30 - $100

**Pro Tip**: Start with free trial credits to test everything!

---

**Good luck! You're ready to build amazing AI calling experiences! 🚀📞✨**
