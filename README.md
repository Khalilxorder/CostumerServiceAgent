# 🤖 SecureVoice AI - Non-Programmer Friendly Voice AI Platform

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-2.3+-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**A complete AI-powered voice calling platform designed for non-programmers.** Make automated calls with GPT-4, manage campaigns, and configure everything through a beautiful web interface - **no terminal commands required!**

---

## ✨ What Makes This Special

### 🚫 **NO Terminal Commands**
- Configure everything through the web UI
- No `.env` file editing
- No manual service management
- Click buttons, enter keys, done!

### 🎯 **Non-Programmer Friendly**
- Beautiful, intuitive interface
- Real-time status dashboard
- One-click service testing
- Clear error messages with fix suggestions

### 🔒 **Enterprise Security**
- Fernet encryption for API keys
- JWT authentication
- Database-backed settings
- User isolation

### ⚡ **Modern Features**
- Switch AI models on the fly (GPT-4, GPT-4 Turbo, GPT-4o Mini)
- Auto-launch ngrok tunnels with one click
- Real-time system health monitoring
- Test each service individually with timing

---

## 🎥 Quick Demo

**Setup Time:** ~3 minutes from install to first call

1. Open app → Settings tab
2. Paste API keys (OpenAI, Twilio)
3. Click "Test Connection" buttons ✓
4. Go to Dashboard → Click "START TUNNEL"
5. Copy public URL → Configure Twilio webhook
6. Make your first AI call!

---

## 🚀 Features

### Phase 1: API Key Management ✅
- **Secure credential storage** with Fernet encryption
- **Test buttons** for instant connectivity verification
- **Visual status indicators** (green/red)
- **No .env file editing** - all through UI

### Phase 2: ngrok Auto-Starter ✅
- **One-click tunnel launch** - no terminal needed
- **Auto URL extraction** and display
- **Copy button** for easy Twilio setup
- **Real-time status** on dashboard

### Phase 3: Model Selection ✅
- **Switch LLM models**: GPT-4o Mini, GPT-4 Turbo, GPT-4
- **Choose Whisper size**: Tiny, Base, Small
- **Select TTS voice**: 6 professional voices
- **Adjust speech rate**: 0.5x to 1.5x
- **No restarts needed** - changes apply instantly

### Phase 4: Status Dashboard ✅
- **Real-time health checks** for all services
- **Color-coded indicators**: 🟢 Working, 🟡 Not Configured, 🔴 Error
- **Actionable suggestions** for fixing issues
- **Overall system summary** at a glance

### Phase 5: Service Testing ✅
- **Real connectivity tests** (not just validation)
- **Response timing** in milliseconds
- **Detailed error messages** with solutions
- **Individual service testing**: OpenAI, Twilio, Whisper, TTS

---

## 📋 Prerequisites

- **Python 3.9+** (Download: [python.org](https://www.python.org/downloads/))
- **OpenAI API Key** (Sign up: [platform.openai.com](https://platform.openai.com/))
- **Twilio Account** (Free trial: [twilio.com](https://www.twilio.com/try-twilio))
- **ngrok** (Download: [ngrok.com](https://ngrok.com/download))

---

## 🛠️ Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/securevoice-ai.git
cd securevoice-ai
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create Environment File (Optional)
While not required (you can configure everything in the UI), you can optionally create a `.env` file:
```bash
cp .env.example .env
```

### 4. Start the Application
```bash
python app.py
```

The app will start on: **http://localhost:8000**

---

## 📖 Quick Start Guide

### Step 1: Open Application
Navigate to `http://localhost:8000` in your browser.

### Step 2: Create Account
1. Click "Create one" to show registration form
2. Enter your details (Name, Email, Password)
3. Click "Create Account"

### Step 3: Configure API Keys
1. Go to **Settings** tab
2. Enter your credentials:
   - **OpenAI API Key** (starts with `sk-`)
   - **Twilio Account SID** (starts with `AC`)
   - **Twilio Auth Token**
   - **Twilio Phone Number** (format: `+1234567890`)
3. Click **"💾 Save Credentials"**
4. Click **"🔗 Test Connection"** to verify

### Step 4: Choose AI Models
1. Scroll to **"🤖 AI Model Selection"** section
2. Select your preferences:
   - **LLM**: GPT-4o Mini (fast) or GPT-4 (best quality)
   - **Whisper**: Tiny (fast) or Small (accurate)
   - **TTS Voice**: Choose from 6 voices
   - **Speech Rate**: Normal (1.0x) recommended
3. Click **"⚙️ Apply Changes"**

### Step 5: Start ngrok Tunnel
1. Go to **Dashboard** tab
2. Click **"🚀 START TUNNEL"** button
3. Wait for public URL to appear
4. Click **"📋 COPY URL"**

### Step 6: Configure Twilio Webhook
1. Go to [Twilio Console](https://console.twilio.com)
2. Navigate to **Phone Numbers** → Your number
3. Scroll to **Voice Configuration**
4. Under "A call comes in":
   - Set webhook URL: `https://YOUR-NGROK-URL.ngrok.io/api/voice/incoming`
   - Method: `POST`
5. Click **Save**

### Step 7: Make Your First Call!
1. Go to **Campaigns** tab
2. Click **"+ New Campaign"**
3. Fill in campaign details
4. Import contacts (CSV) or add manually
5. Click **"Start Campaign"**

---

## 🎨 UI Overview

### Dashboard Tab
- **System Status Panel**: See all service statuses at a glance
- **ngrok Tunnel Control**: Start/stop tunnel with one click
- **Health Summary**: Overall system readiness

### Settings Tab
- **API Keys & Credentials**: Secure input fields with test buttons
- **AI Model Selection**: Choose models without restart
- **System Readiness Checklist**: See what's configured

### Campaigns Tab
- **Campaign Management**: Create and manage call campaigns
- **Contact Lists**: Import CSV files with drag-and-drop
- **Call Analytics**: Real-time statistics and outcomes

### Contacts Tab
- **Contact Management**: Add/edit/delete contacts
- **Import/Export**: CSV support for bulk operations
- **Search & Filter**: Find contacts quickly

---

## 🔧 Configuration Options

### LLM Models
| Model | Speed | Quality | Cost | Best For |
|-------|-------|---------|------|----------|
| GPT-4o Mini | ⚡ Fastest | Good | $ | Testing, demos |
| GPT-4 Turbo | ⚖️ Balanced | Great | $$ | Production calls |
| GPT-4 | 🐢 Slower | 👑 Best | $$$ | Critical conversations |

### Whisper Sizes
| Size | Download | Speed | Accuracy | Best For |
|------|----------|-------|----------|----------|
| Tiny | 39 MB | ⚡ Fast | Medium | Quick demos |
| Base | 140 MB | ⚖️ Balanced | Good | General use |
| Small | 466 MB | 🐢 Slow | Excellent | High accuracy needs |

### TTS Voices
- **Alloy**: Neutral, professional
- **Echo**: Calm, measured
- **Fable**: Warm, friendly
- **Onyx**: Deep, authoritative
- **Nova**: Bright, energetic
- **Shimmer**: Crisp, clear

---

## 🔐 Security Features

### Encryption
- ✅ Fernet cipher for API keys
- ✅ Industry-standard encryption
- ✅ Keys stored encrypted in database
- ✅ Decryption only when needed

### Authentication
- ✅ JWT tokens for API endpoints
- ✅ Session-based user tracking
- ✅ User isolation (user_id)
- ✅ Secure password hashing

### Data Protection
- ✅ No credentials in logs
- ✅ Sensitive values redacted in responses
- ✅ Database user isolation
- ✅ Audit logging of changes

---

## 📊 API Endpoints

### API Key Management
- `GET /api/keys/status` - Check configuration status
- `POST /api/keys/save` - Save API keys (encrypted)
- `POST /api/keys/test` - Test API connectivity

### ngrok Management
- `POST /api/ngrok/start` - Start ngrok tunnel
- `POST /api/ngrok/stop` - Stop ngrok tunnel
- `GET /api/ngrok/status` - Get tunnel status

### Model Selection
- `GET /api/models/preferences` - Get current model settings
- `POST /api/models/preferences` - Save model preferences
- `POST /api/models/apply` - Apply model changes

### System Health
- `GET /api/system/health` - Comprehensive health check

### Service Testing
- `POST /api/test/openai` - Test OpenAI connectivity
- `POST /api/test/twilio` - Test Twilio credentials
- `POST /api/test/whisper` - Test Whisper availability
- `POST /api/test/tts` - Test TTS functionality

---

## 🐛 Troubleshooting

### OpenAI Test Fails
- ✅ Verify API key starts with `sk-`
- ✅ Check key hasn't expired
- ✅ Ensure account has credits
- ✅ Try test button again after fixing

### Twilio Test Fails
- ✅ Verify Account SID starts with `AC`
- ✅ Check Auth Token is correct
- ✅ Ensure phone number format: `+1234567890`
- ✅ Verify account is active (not suspended)

### ngrok Won't Start
- ✅ Make sure ngrok is installed
- ✅ Add ngrok to PATH environment variable
- ✅ Check port 8000 isn't already in use
- ✅ Try manual start: `ngrok http 8000`

### Dashboard Shows Errors
- ✅ Go to Settings → Check all credentials
- ✅ Click individual test buttons
- ✅ Fix any red indicators
- ✅ Click "Refresh Status" on Dashboard

---

## 📱 System Requirements

### Minimum
- **OS**: Windows 10, macOS 10.14+, Linux (Ubuntu 18.04+)
- **RAM**: 4 GB
- **Storage**: 2 GB free space
- **Internet**: Stable broadband connection

### Recommended
- **RAM**: 8 GB or more
- **Storage**: 5 GB free space (for local Whisper models)
- **CPU**: Multi-core processor for faster processing

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenAI** for GPT-4 and Whisper APIs
- **Twilio** for programmable voice platform
- **Flask** for the web framework
- **ngrok** for secure tunneling

---

## 📧 Support

Having issues? Need help?

1. Check the **Troubleshooting** section above
2. Review the **Phase Documentation** files
3. Open an issue on GitHub
4. Check the Dashboard for status indicators

---

## 🗺️ Roadmap

### Completed ✅
- [x] Phase 1: API Key Management
- [x] Phase 2: ngrok Auto-Starter
- [x] Phase 3: Model Selection
- [x] Phase 4: Status Dashboard
- [x] Phase 5: Service Testing (Backend)

### In Progress 🚧
- [ ] Phase 5: Service Testing (Frontend)
- [ ] Phase 6: Setup Wizard
- [ ] Phase 7: Enhanced Error Messages

### Future 🔮
- [ ] Multi-language support
- [ ] Voice cloning (XTTS)
- [ ] Advanced analytics
- [ ] Campaign scheduling
- [ ] A/B testing for scripts

---

## 📸 Screenshots

### Dashboard - System Status
![System Status Dashboard showing all service indicators]

### Settings - API Configuration
![Settings panel with API key inputs and test buttons]

### Settings - Model Selection
![Model selection dropdowns for LLM, Whisper, TTS]

### Dashboard - ngrok Control
![ngrok tunnel control with START button and URL display]

---

## 💡 Tips for Non-Programmers

### Getting Started
1. **Don't panic!** Everything is designed to be simple
2. **Follow the Quick Start** guide step by step
3. **Use the test buttons** to verify each step
4. **Watch the Dashboard** for status updates

### Common Questions
**Q: Do I need to know programming?**  
A: No! Everything is configured through the web interface.

**Q: Do I need to use the terminal?**  
A: No! The only terminal command is `python app.py` to start the app.

**Q: What if something breaks?**  
A: Check the Dashboard - it shows exactly what's wrong and how to fix it.

**Q: Can I change models later?**  
A: Yes! Go to Settings → Model Selection → Choose new models → Click Apply.

**Q: Is my API key safe?**  
A: Yes! Keys are encrypted with Fernet cipher and stored securely.

---

## 🔗 Quick Links

- **OpenAI Dashboard**: [platform.openai.com](https://platform.openai.com/)
- **Twilio Console**: [console.twilio.com](https://console.twilio.com/)
- **ngrok Download**: [ngrok.com/download](https://ngrok.com/download)
- **Python Download**: [python.org](https://www.python.org/downloads/)

---

**Made with ❤️ for non-programmers who want to harness the power of AI**

*No terminal knowledge required. No .env editing needed. Just click and go!*
