# Changelog

All notable changes to SecureVoice AI will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Phase 5: Service test buttons in frontend UI
- Phase 6: First-time setup wizard
- Phase 7: Enhanced error messages with help links
- Dark mode theme
- Mobile-responsive design

---

## [1.0.0] - 2025-10-28

### Major Release - Non-Programmer Friendly Platform

This release transforms the platform from a developer-only tool to a fully non-programmer friendly application. Users can now configure everything through the UI without terminal commands or .env file editing.

### Added - Phase 1: API Key Management ✅
- Secure API key storage with Fernet encryption
- Web UI for entering OpenAI, Twilio, Google, ElevenLabs credentials
- Test buttons for instant connectivity verification
- Visual status indicators (green/red)
- JWT authentication for all API endpoints
- Database-backed encrypted settings storage
- User isolation with user_id
- Endpoints:
  - `POST /api/keys/save` - Save encrypted API keys
  - `GET /api/keys/status` - Check configuration status
  - `POST /api/keys/test` - Test API connectivity

### Added - Phase 2: ngrok Auto-Starter ✅
- NgrokManager class for subprocess lifecycle management
- One-click ngrok tunnel launch from Dashboard
- Automatic public URL extraction and display
- Copy-to-clipboard functionality for URLs
- Real-time tunnel status indicators
- Start/stop/status controls
- Endpoints:
  - `POST /api/ngrok/start` - Start ngrok tunnel
  - `POST /api/ngrok/stop` - Stop ngrok tunnel
  - `GET /api/ngrok/status` - Get tunnel status and URL

### Added - Phase 3: Model Selection ✅
- UI dropdowns for model selection (no restart needed)
- LLM options: GPT-4o Mini, GPT-4 Turbo, GPT-4
- Whisper sizes: Tiny, Base, Small
- TTS voices: Alloy, Echo, Fable, Onyx, Nova, Shimmer
- Speech rate adjustment: 0.5x to 1.5x
- Database persistence of preferences
- Save vs Apply separation (save for later vs activate now)
- Endpoints:
  - `GET /api/models/preferences` - Get current settings
  - `POST /api/models/preferences` - Save preferences
  - `POST /api/models/apply` - Apply and activate models

### Added - Phase 4: Status Dashboard ✅
- Comprehensive system health check endpoint
- Real-time status monitoring for 5 services:
  - OpenAI (API key validation)
  - Twilio (credentials verification)
  - ngrok (tunnel status + URL)
  - Whisper (availability + model size)
  - TTS (OpenAI integration + voice)
- Color-coded status cards:
  - 🟢 Green: Working/Connected
  - 🟡 Yellow: Not Configured
  - 🔴 Red: Error/Invalid
  - ⚪ Gray: Inactive/Not Available
- Overall health summary
- Actionable suggestions for fixing issues
- Auto-load on dashboard tab open
- Manual refresh button
- Endpoint:
  - `GET /api/system/health` - Comprehensive diagnostics

### Added - Phase 5: Service Testing (Backend) ✅
- Real connectivity tests (not just format validation)
- Response timing measurement in milliseconds
- Detailed error messages with fix suggestions
- Smart error detection and categorization
- Test endpoints for individual services:
  - `POST /api/test/openai` - Real GPT API call
  - `POST /api/test/twilio` - Account verification
  - `POST /api/test/whisper` - Model loading test
  - `POST /api/test/tts` - Audio generation test

### Changed
- Settings panel now includes model selection UI
- Dashboard includes system status overview
- All API keys stored encrypted (migration from .env)
- JWT authentication added to all new endpoints

### Security
- Fernet encryption for sensitive credentials
- JWT token authentication
- User isolation in database
- No credentials logged
- Secure error messages (no key exposure)

### Documentation
- Comprehensive README with non-programmer focus
- Phase-specific documentation files
- Contributing guidelines
- MIT License
- Detailed API documentation

---

## [0.9.0] - 2025-10-23

### Base Platform Release

### Added
- Flask backend with REST API
- Twilio integration for voice calls
- OpenAI GPT-4 integration
- Whisper speech-to-text
- OpenAI TTS text-to-speech
- Campaign management system
- Contact list management
- Call analytics and tracking
- CSV import/export
- User authentication system
- Database models for users, campaigns, contacts

### Features
- Create and manage call campaigns
- Import contacts via CSV
- Real-time call status tracking
- Call outcome analytics
- Multi-provider support (OpenAI, Google, Anthropic)
- Local and cloud AI model options

---

## Version History Summary

### 1.0.0 (Current) - The Non-Programmer Release
**Focus**: Complete UI-based configuration, no terminal needed
**Code**: ~1,370 lines added (950 backend, 420 frontend)
**Endpoints**: 14 new REST APIs
**Features**: 5 major phases complete

### 0.9.0 - Base Platform
**Focus**: Core calling functionality
**Code**: Original implementation
**Features**: Campaigns, contacts, analytics

---

## Breaking Changes

### 1.0.0
- API keys should now be entered through UI (Settings tab)
- .env file configuration deprecated (still supported for backward compatibility)
- New JWT authentication required for new endpoints
- Database migration needed for Settings table

---

## Migration Guide

### From 0.9.0 to 1.0.0

1. **Database Migration**:
   ```bash
   # Settings table will be created automatically on first run
   python app.py
   ```

2. **API Keys**:
   - Old: Edit .env file
   - New: Go to Settings tab → Enter keys → Save
   - Note: .env still works for backward compatibility

3. **ngrok**:
   - Old: Run `ngrok http 8000` in terminal
   - New: Click "START TUNNEL" button in Dashboard

4. **Models**:
   - Old: Edit .env file, restart app
   - New: Settings → Model Selection → Apply Changes

---

## Upcoming Features

### Phase 5 Frontend (Next Release)
- Test button UI in Settings
- Visual test result display
- Timing indicators
- Auto-run on settings open

### Phase 6: Setup Wizard
- Auto-appear on first login
- 5-step guided setup
- Progress tracking
- Validation at each step

### Phase 7: Error Improvements
- Enhanced error messages
- Help links
- Documentation references
- Clear next steps

---

## Statistics

### Version 1.0.0
- **Development Time**: ~15-20 hours
- **Lines of Code Added**: 1,370+
- **New Endpoints**: 14
- **JavaScript Functions**: 18+
- **UI Panels**: 4 major panels
- **Documentation Pages**: 6
- **Security Features**: Fernet encryption, JWT auth, user isolation

---

[Unreleased]: https://github.com/yourusername/securevoice-ai/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/securevoice-ai/releases/tag/v1.0.0
[0.9.0]: https://github.com/yourusername/securevoice-ai/releases/tag/v0.9.0
