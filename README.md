# YouTube View Bot 🤖

A Python automation bot that uses Selenium WebDriver to open multiple Chrome browser windows and automatically play YouTube videos with periodic refreshing.

## ⚠️ Disclaimer

This bot is created for educational purposes only. Please use responsibly and in accordance with YouTube's Terms of Service. The authors are not responsible for any misuse of this software.

## 🚀 Features

- **Multi-Window Support**: Opens multiple Chrome browser windows simultaneously
- **Auto-Play**: Automatically clicks play button or uses spacebar to start videos
- **Smart Refresh**: Periodically refreshes and replays videos
- **Stealth Mode**: Configured to be less detectable by automation detection systems
- **Error Handling**: Robust error handling for reliable operation
- **URL Validation**: Automatically validates and formats YouTube URLs
- **Real-time Feedback**: Console output showing current operations

## 📋 Prerequisites

- Python 3.7 or higher
- Google Chrome browser installed
- Internet connection

## 🛠️ Installation

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/Shriii19/you-tube-view-bot.git
   cd you-tube-view-bot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install required packages**
   ```bash
   pip install selenium
   ```

## 🎯 Usage

1. **Run the bot**
   ```bash
   python ytbot.py
   ```

2. **Enter YouTube URL**
   - Paste any YouTube video URL (e.g., `https://youtu.be/dQw4w9WgXcQ`)
   - Or press Enter to use the default test video

3. **Specify number of windows**
   - Enter the number of browser windows to open
   - Or press Enter to use default (2 windows)

4. **Watch the magic happen!**
   - The bot will open Chrome windows
   - Navigate to the YouTube video
   - Automatically start playing
   - Refresh every 10 seconds and replay

## 📁 Project Structure

```
you-tube-view-bot/
├── ytbot.py           # Main bot script
├── test_ytbot.py      # Test version with preset values
├── README.md          # This file
└── .venv/            # Virtual environment (created after setup)
```

## ⚙️ Configuration

You can modify these variables in `ytbot.py`:

- **`RefRate`**: Time between refreshes (default: 10 seconds)
- **Default URL**: Change the fallback YouTube URL
- **Chrome Options**: Modify browser behavior and stealth settings

## 🔧 How It Works

1. **Browser Setup**: Configures Chrome with stealth options to avoid detection
2. **Navigation**: Opens specified number of browser windows and navigates to YouTube URL
3. **Auto-Play**: Attempts to click YouTube's play button, falls back to spacebar
4. **Refresh Loop**: Continuously refreshes pages and restarts video playback
5. **Error Handling**: Handles individual window failures without stopping other windows

## 🛡️ Stealth Features

- Disables automation detection features
- Removes webdriver property from navigator object
- Uses realistic user interaction patterns
- Configurable delays between actions

## 🐛 Troubleshooting

### Common Issues:

1. **Chrome version compatibility**
   - Solution: The bot uses Selenium's automatic driver management

2. **Videos not playing**
   - Check if the YouTube URL is valid
   - Ensure internet connection is stable
   - Some videos may have autoplay restrictions

3. **Windows not opening**
   - Verify Chrome browser is installed
   - Check if any antivirus is blocking Selenium

### Error Messages:

- **"SessionNotCreatedException"**: Chrome/ChromeDriver version mismatch
- **"WebDriverException"**: Chrome browser not found
- **"TimeoutException"**: Network or loading issues

## 📊 Console Output Example

```
Using URL: https://youtu.be/dQw4w9WgXcQ
Opening 2 browser windows
Opening browser window 1...
Navigating to URL: https://youtu.be/dQw4w9WgXcQ
Current URL for window 1: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Clicked play button for window 1
Opening browser window 2...
Navigating to URL: https://youtu.be/dQw4w9WgXcQ
Current URL for window 2: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Pressed space key for window 2
Waiting 10 seconds before next refresh...
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📜 License

This project is provided "as is" for educational purposes. Users are responsible for complying with all applicable laws and terms of service.

## ⭐ Support

If you find this project helpful, please give it a star! ⭐

## 📞 Contact

- GitHub: [@Shriii19](https://github.com/Shriii19)
- Repository: [you-tube-view-bot](https://github.com/Shriii19/you-tube-view-bot)

---

**Remember**: Use this tool responsibly and ethically! 🙏
