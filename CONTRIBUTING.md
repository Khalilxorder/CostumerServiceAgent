# Contributing to SecureVoice AI

Thank you for your interest in contributing to SecureVoice AI! 🎉

## How to Contribute

### 1. Fork the Repository
Click the "Fork" button at the top right of the repository page.

### 2. Clone Your Fork
```bash
git clone https://github.com/YOUR-USERNAME/securevoice-ai.git
cd securevoice-ai
```

### 3. Create a Branch
```bash
git checkout -b feature/your-feature-name
```

### 4. Make Your Changes
- Follow the existing code style
- Add comments where necessary
- Test your changes thoroughly

### 5. Commit Your Changes
```bash
git add .
git commit -m "Add: Brief description of your changes"
```

### 6. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 7. Create a Pull Request
Go to the original repository and click "New Pull Request"

## Code Style Guidelines

### Python (Backend)
- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to functions
- Keep functions focused and small

### JavaScript (Frontend)
- Use `async/await` for asynchronous operations
- Add comments for complex logic
- Use meaningful function names
- Keep functions under 50 lines when possible

### HTML/CSS
- Use semantic HTML tags
- Keep styling consistent with existing UI
- Add comments for complex sections
- Maintain accessibility standards

## What We're Looking For

### Bug Fixes
- Clear description of the bug
- Steps to reproduce
- Your solution
- Test results

### New Features
- Description of the feature
- Why it's useful
- How it works
- Impact on existing functionality

### Documentation
- Spelling/grammar fixes
- Clarifications
- New examples
- Tutorial improvements

### UI/UX Improvements
- Screenshots of before/after
- Explanation of improvements
- User experience considerations

## Testing

Before submitting:
1. Test your changes locally
2. Verify no existing functionality breaks
3. Check for console errors
4. Test on different browsers if UI changes

## Pull Request Guidelines

### Title
Use clear, descriptive titles:
- ✅ "Add: Test button for Whisper service"
- ✅ "Fix: ngrok URL not copying to clipboard"
- ❌ "Update stuff"
- ❌ "Changes"

### Description
Include:
- **What**: What does this PR do?
- **Why**: Why is this change needed?
- **How**: How does it work?
- **Testing**: How did you test it?

### Example PR Description
```markdown
## What
Adds a test button for the Whisper service in the Settings panel.

## Why
Users need to verify their Whisper configuration is working before making calls.

## How
- Added /api/test/whisper endpoint
- Created testWhisper() JavaScript function
- Added button to Settings UI
- Returns timing and model size info

## Testing
- Tested with local Whisper installation
- Tested without Whisper (fallback message)
- Verified button styling matches other test buttons
- Checked error handling with invalid models
```

## Code Review Process

1. **Automated Checks**: Your PR will be automatically checked for:
   - Code style
   - Breaking changes
   - Test failures

2. **Manual Review**: A maintainer will review your code for:
   - Code quality
   - Security implications
   - Compatibility
   - Documentation

3. **Feedback**: You may receive feedback requesting changes

4. **Approval**: Once approved, your PR will be merged!

## Areas We Need Help

### High Priority
- [ ] Phase 5 Frontend: Test button UI implementation
- [ ] Phase 6: Setup wizard for first-time users
- [ ] Phase 7: Enhanced error messages
- [ ] Additional TTS voice options
- [ ] Improved campaign analytics

### Medium Priority
- [ ] Dark mode theme
- [ ] Mobile-responsive design
- [ ] Export campaign results
- [ ] Batch contact import improvements
- [ ] Voice recording for scripts

### Low Priority
- [ ] Internationalization (i18n)
- [ ] Additional language support
- [ ] Advanced scheduling options
- [ ] Custom webhook integrations

## Questions?

- Open an issue for questions
- Tag issues with "question" label
- Check existing issues first

## Code of Conduct

### Our Standards
- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Keep discussions professional

### Unacceptable Behavior
- Harassment or discrimination
- Trolling or insulting comments
- Personal attacks
- Publishing others' private information

## Recognition

Contributors will be:
- Listed in the README
- Mentioned in release notes
- Given credit for their work

## Thank You!

Every contribution, no matter how small, makes a difference. Thank you for helping make SecureVoice AI better! 🙏

---

**Questions?** Open an issue or reach out to the maintainers.
