#!/bin/bash

echo "============================================================"
echo "ChromeDriver Setup for Chrome 144"
echo "============================================================"
echo ""

# Create a directory for chromedriver
mkdir -p drivers
cd drivers

echo "📥 Downloading ChromeDriver for Chrome 144..."
echo ""

# Download ChromeDriver for Mac (Chrome 144)
curl -L -o chromedriver-mac-x64.zip "https://storage.googleapis.com/chrome-for-testing-public/144.0.7559.133/mac-x64/chromedriver-mac-x64.zip"

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Download completed"
    echo ""
    echo "📦 Extracting ChromeDriver..."
    unzip -q chromedriver-mac-x64.zip
    
    echo "✓ Extraction completed"
    echo ""
    echo "🔧 Setting up ChromeDriver..."
    
    # Make it executable
    chmod +x chromedriver-mac-x64/chromedriver
    
    # Remove quarantine attribute (macOS security)
    xattr -d com.apple.quarantine chromedriver-mac-x64/chromedriver 2>/dev/null
    
    echo "✓ ChromeDriver is ready!"
    echo ""
    echo "============================================================"
    echo "✅ SETUP COMPLETE!"
    echo "============================================================"
    echo ""
    echo "ChromeDriver location: $(pwd)/chromedriver-mac-x64/chromedriver"
    echo ""
    echo "Next step: Run the automation script"
    echo "  python3 google_forms_automation_fixed.py"
    echo ""
else
    echo ""
    echo "❌ Download failed. Please check your internet connection."
    echo ""
    echo "Manual download option:"
    echo "Visit: https://googlechromelabs.github.io/chrome-for-testing/"
    echo "Download ChromeDriver for Chrome 144"
    echo ""
fi

cd ..
