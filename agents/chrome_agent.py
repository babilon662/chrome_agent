"""
Chrome Agent - Expert in Google Chrome Extension Development
Specializes in designing and creating Chrome extensions.
"""

from typing import Dict, Any, List
import json
from agent_manager import BaseAgent


class ChromeAgent(BaseAgent):
    """Agent specialized in Google Chrome extension development"""
    
    def __init__(self):
        super().__init__(
            name="chrome_agent",
            expertise="Designing and creating Google Chrome extensions"
        )
        self.capabilities = [
            "Chrome Extension Architecture Design",
            "Manifest V3 Configuration",
            "Content Scripts Development",
            "Background Service Workers",
            "Popup and Options Pages",
            "Chrome API Integration",
            "Extension Security Best Practices",
            "Publishing to Chrome Web Store",
            "Extension Performance Optimization",
            "Cross-browser Compatibility"
        ]
        
        self.manifest_templates = {
            "basic": self._get_basic_manifest_template(),
            "content_script": self._get_content_script_manifest_template(),
            "popup": self._get_popup_manifest_template(),
            "advanced": self._get_advanced_manifest_template()
        }
    
    def process_request(self, request: str) -> Dict[str, Any]:
        """Process a Chrome extension development request"""
        request_lower = request.lower()
        
        if "manifest" in request_lower:
            return self._handle_manifest_request(request)
        elif "content script" in request_lower:
            return self._handle_content_script_request(request)
        elif "popup" in request_lower:
            return self._handle_popup_request(request)
        elif "background" in request_lower or "service worker" in request_lower:
            return self._handle_background_request(request)
        elif "architecture" in request_lower or "structure" in request_lower:
            return self._handle_architecture_request(request)
        elif "api" in request_lower:
            return self._handle_api_request(request)
        elif "security" in request_lower:
            return self._handle_security_request(request)
        elif "publish" in request_lower:
            return self._handle_publishing_request(request)
        else:
            return self._handle_general_request(request)
    
    def get_capabilities(self) -> List[str]:
        """Return list of agent capabilities"""
        return self.capabilities
    
    def _handle_manifest_request(self, request: str) -> Dict[str, Any]:
        """Handle manifest.json related requests"""
        return {
            "topic": "Manifest Configuration",
            "response": "I can help you create a manifest.json file for your Chrome extension.",
            "templates": self.manifest_templates,
            "best_practices": [
                "Use Manifest V3 for new extensions (V2 is deprecated)",
                "Minimize required permissions",
                "Use host_permissions instead of permissions for URLs",
                "Implement service workers instead of background pages",
                "Use declarativeNetRequest for request modification"
            ],
            "documentation": "https://developer.chrome.com/docs/extensions/mv3/manifest/"
        }
    
    def _handle_content_script_request(self, request: str) -> Dict[str, Any]:
        """Handle content script related requests"""
        return {
            "topic": "Content Scripts",
            "response": "Content scripts run in the context of web pages and can read/modify page content.",
            "example_code": self._get_content_script_example(),
            "best_practices": [
                "Use isolated world to avoid conflicts with page scripts",
                "Minimize DOM manipulation for performance",
                "Use message passing to communicate with background scripts",
                "Inject scripts dynamically when needed",
                "Handle dynamic content with MutationObserver"
            ],
            "tips": [
                "Content scripts can't access Chrome APIs directly (except chrome.runtime)",
                "Use chrome.runtime.sendMessage() to communicate with background",
                "Match patterns control which pages the script runs on"
            ]
        }
    
    def _handle_popup_request(self, request: str) -> Dict[str, Any]:
        """Handle popup UI related requests"""
        return {
            "topic": "Popup Interface",
            "response": "Popup provides the UI that appears when users click the extension icon.",
            "example_structure": self._get_popup_example(),
            "best_practices": [
                "Keep popup HTML lightweight and fast",
                "Use chrome.storage to persist user settings",
                "Implement responsive design for different screen sizes",
                "Use modern frameworks like React or Vue if needed",
                "Handle popup closure gracefully"
            ],
            "tips": [
                "Popup can access most Chrome APIs",
                "Popup context is destroyed when closed",
                "Use chrome.action API to control the icon"
            ]
        }
    
    def _handle_background_request(self, request: str) -> Dict[str, Any]:
        """Handle background/service worker requests"""
        return {
            "topic": "Background Service Workers",
            "response": "Service workers handle events and provide extension logic that doesn't need UI.",
            "example_code": self._get_background_example(),
            "best_practices": [
                "Service workers are event-driven and terminate when idle",
                "Use chrome.alarms for periodic tasks",
                "Store state in chrome.storage, not in memory",
                "Handle installation and updates properly",
                "Use async/await for cleaner code"
            ],
            "common_apis": [
                "chrome.runtime - Extension lifecycle events",
                "chrome.tabs - Tab management",
                "chrome.storage - Persistent storage",
                "chrome.alarms - Scheduled tasks",
                "chrome.notifications - System notifications"
            ]
        }
    
    def _handle_architecture_request(self, request: str) -> Dict[str, Any]:
        """Handle architecture and project structure requests"""
        return {
            "topic": "Extension Architecture",
            "response": "Proper architecture ensures maintainable and scalable extensions.",
            "project_structure": self._get_project_structure(),
            "architecture_patterns": [
                "Separate concerns: UI, business logic, and API calls",
                "Use message passing for component communication",
                "Implement a state management pattern",
                "Create reusable modules and utilities",
                "Use build tools (webpack, vite) for complex projects"
            ],
            "components": {
                "manifest.json": "Extension configuration",
                "background.js": "Event handlers and business logic",
                "content.js": "Page interaction scripts",
                "popup.html/js": "Extension UI",
                "options.html/js": "Settings page",
                "icons/": "Extension icons (16, 48, 128px)"
            }
        }
    
    def _handle_api_request(self, request: str) -> Dict[str, Any]:
        """Handle Chrome API related requests"""
        return {
            "topic": "Chrome Extension APIs",
            "response": "Chrome provides extensive APIs for extension functionality.",
            "commonly_used_apis": {
                "chrome.storage": "Store and retrieve data",
                "chrome.tabs": "Interact with browser tabs",
                "chrome.runtime": "Extension lifecycle and messaging",
                "chrome.action": "Control extension icon and popup",
                "chrome.scripting": "Inject scripts and CSS",
                "chrome.alarms": "Schedule code to run periodically",
                "chrome.notifications": "Display notifications",
                "chrome.contextMenus": "Add items to context menu",
                "chrome.bookmarks": "Access and modify bookmarks",
                "chrome.history": "Interact with browser history"
            },
            "api_permissions": "Most APIs require corresponding permissions in manifest.json",
            "documentation": "https://developer.chrome.com/docs/extensions/reference/"
        }
    
    def _handle_security_request(self, request: str) -> Dict[str, Any]:
        """Handle security best practices requests"""
        return {
            "topic": "Extension Security",
            "response": "Security is critical for Chrome extensions.",
            "best_practices": [
                "Request minimum necessary permissions",
                "Use Content Security Policy (CSP)",
                "Validate and sanitize all user inputs",
                "Avoid eval() and inline scripts",
                "Use HTTPS for all external requests",
                "Implement proper authentication",
                "Protect sensitive data with encryption",
                "Regular security audits and updates"
            ],
            "common_vulnerabilities": [
                "Cross-Site Scripting (XSS)",
                "Cross-Site Request Forgery (CSRF)",
                "Sensitive data exposure",
                "Insufficient permission validation",
                "Insecure external API calls"
            ],
            "csp_example": "content_security_policy: { extension_pages: \"script-src 'self'; object-src 'self'\" }"
        }
    
    def _handle_publishing_request(self, request: str) -> Dict[str, Any]:
        """Handle Chrome Web Store publishing requests"""
        return {
            "topic": "Publishing to Chrome Web Store",
            "response": "Steps to publish your extension to the Chrome Web Store.",
            "publishing_steps": [
                "1. Create a developer account ($5 one-time fee)",
                "2. Prepare extension package (zip all files)",
                "3. Create store listing with description and screenshots",
                "4. Set up pricing and distribution",
                "5. Submit for review",
                "6. Address any review feedback",
                "7. Publish and promote your extension"
            ],
            "listing_requirements": [
                "Detailed description (minimum 132 characters)",
                "At least one 1280x800 or 640x400 screenshot",
                "128x128 icon",
                "Category selection",
                "Privacy policy (if handling user data)"
            ],
            "review_tips": [
                "Clearly describe all permissions",
                "Provide detailed review notes",
                "Test thoroughly before submission",
                "Follow Chrome Web Store policies",
                "Respond quickly to review feedback"
            ],
            "dashboard_url": "https://chrome.google.com/webstore/devconsole"
        }
    
    def _handle_general_request(self, request: str) -> Dict[str, Any]:
        """Handle general Chrome extension development questions"""
        return {
            "topic": "Chrome Extension Development",
            "response": f"I'm an expert in Chrome extension development. I can help with: {', '.join(self.capabilities[:5])}...",
            "capabilities": self.capabilities,
            "getting_started": [
                "1. Create a manifest.json file",
                "2. Build your extension components (popup, content scripts, background)",
                "3. Test in Chrome by loading unpacked extension",
                "4. Debug using Chrome DevTools",
                "5. Package and publish to Chrome Web Store"
            ],
            "resources": [
                "Official docs: https://developer.chrome.com/docs/extensions/",
                "Manifest V3: https://developer.chrome.com/docs/extensions/mv3/intro/",
                "API Reference: https://developer.chrome.com/docs/extensions/reference/",
                "Samples: https://github.com/GoogleChrome/chrome-extensions-samples"
            ]
        }
    
    def _get_basic_manifest_template(self) -> Dict[str, Any]:
        """Return basic manifest.json template"""
        return {
            "manifest_version": 3,
            "name": "My Chrome Extension",
            "version": "1.0.0",
            "description": "A simple Chrome extension",
            "icons": {
                "16": "icons/icon16.png",
                "48": "icons/icon48.png",
                "128": "icons/icon128.png"
            },
            "action": {
                "default_popup": "popup.html",
                "default_icon": {
                    "16": "icons/icon16.png",
                    "48": "icons/icon48.png"
                }
            }
        }
    
    def _get_content_script_manifest_template(self) -> Dict[str, Any]:
        """Return manifest template with content scripts"""
        template = self._get_basic_manifest_template()
        template["content_scripts"] = [
            {
                "matches": ["<all_urls>"],
                "js": ["content.js"],
                "css": ["content.css"]
            }
        ]
        template["permissions"] = ["activeTab"]
        return template
    
    def _get_popup_manifest_template(self) -> Dict[str, Any]:
        """Return manifest template with popup"""
        template = self._get_basic_manifest_template()
        template["permissions"] = ["storage", "activeTab"]
        return template
    
    def _get_advanced_manifest_template(self) -> Dict[str, Any]:
        """Return advanced manifest template"""
        template = self._get_basic_manifest_template()
        template["background"] = {
            "service_worker": "background.js"
        }
        template["content_scripts"] = [
            {
                "matches": ["<all_urls>"],
                "js": ["content.js"]
            }
        ]
        template["permissions"] = ["storage", "alarms", "notifications"]
        template["host_permissions"] = ["https://*/*"]
        template["options_page"] = "options.html"
        template["content_security_policy"] = {
            "extension_pages": "script-src 'self'; object-src 'self'"
        }
        return template
    
    def _get_content_script_example(self) -> str:
        """Return content script example code"""
        return '''// content.js - Runs on web pages
console.log('Content script loaded');

// Listen for messages from background script
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'highlightText') {
        highlightText(request.text);
        sendResponse({ success: true });
    }
    return true; // Keep message channel open for async response
});

// Example function to modify page content
function highlightText(text) {
    const bodyText = document.body.innerHTML;
    const highlightedText = bodyText.replace(
        new RegExp(text, 'gi'),
        '<mark>$&</mark>'
    );
    document.body.innerHTML = highlightedText;
}

// Send message to background script
chrome.runtime.sendMessage({
    action: 'pageLoaded',
    url: window.location.href
});'''
    
    def _get_popup_example(self) -> Dict[str, str]:
        """Return popup example structure"""
        return {
            "html": '''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Extension Popup</title>
    <link rel="stylesheet" href="popup.css">
</head>
<body>
    <div class="container">
        <h1>My Extension</h1>
        <button id="actionBtn">Click Me</button>
        <div id="status"></div>
    </div>
    <script src="popup.js"></script>
</body>
</html>''',
            "js": '''// popup.js
document.addEventListener('DOMContentLoaded', () => {
    const actionBtn = document.getElementById('actionBtn');
    const statusDiv = document.getElementById('status');
    
    // Load saved settings
    chrome.storage.sync.get(['setting'], (result) => {
        console.log('Setting:', result.setting);
    });
    
    actionBtn.addEventListener('click', async () => {
        // Get active tab
        const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
        
        // Send message to content script
        chrome.tabs.sendMessage(tab.id, {
            action: 'highlightText',
            text: 'example'
        }, (response) => {
            statusDiv.textContent = 'Action completed!';
        });
    });
});''',
            "css": '''.container {
    width: 300px;
    padding: 20px;
    font-family: Arial, sans-serif;
}

h1 {
    font-size: 18px;
    margin-bottom: 15px;
}

button {
    padding: 10px 20px;
    background-color: #4CAF50;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
}

button:hover {
    background-color: #45a049;
}'''
        }
    
    def _get_background_example(self) -> str:
        """Return background service worker example"""
        return '''// background.js - Service Worker
console.log('Background service worker started');

// Listen for extension installation
chrome.runtime.onInstalled.addListener((details) => {
    if (details.reason === 'install') {
        console.log('Extension installed');
        // Set default values
        chrome.storage.sync.set({ setting: 'default' });
    } else if (details.reason === 'update') {
        console.log('Extension updated');
    }
});

// Listen for messages from content scripts or popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'pageLoaded') {
        console.log('Page loaded:', request.url);
        // Perform background processing
        processPageData(request.url);
    }
    return true;
});

// Listen for tab updates
chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
    if (changeInfo.status === 'complete') {
        console.log('Tab loaded:', tab.url);
    }
});

// Set up periodic task using alarms
chrome.alarms.create('periodicTask', { periodInMinutes: 60 });

chrome.alarms.onAlarm.addListener((alarm) => {
    if (alarm.name === 'periodicTask') {
        console.log('Running periodic task');
        performPeriodicTask();
    }
});

async function processPageData(url) {
    // Example: Save to storage
    const data = await chrome.storage.local.get(['pageHistory']) || { pageHistory: [] };
    data.pageHistory.push({ url, timestamp: Date.now() });
    await chrome.storage.local.set(data);
}

async function performPeriodicTask() {
    // Example periodic task
    const data = await chrome.storage.local.get(['pageHistory']);
    console.log('Total pages visited:', data.pageHistory?.length || 0);
}'''
    
    def _get_project_structure(self) -> Dict[str, str]:
        """Return recommended project structure"""
        return {
            "structure": '''my-chrome-extension/
├── manifest.json           # Extension configuration
├── background.js           # Service worker
├── content.js              # Content script
├── popup.html              # Popup UI
├── popup.js                # Popup logic
├── popup.css               # Popup styles
├── options.html            # Settings page
├── options.js              # Settings logic
├── icons/                  # Extension icons
│   ├── icon16.png
│   ├── icon48.png
│   └── icon128.png
├── lib/                    # Shared libraries
│   └── utils.js
├── assets/                 # Images, fonts, etc.
└── README.md               # Documentation''',
            "description": "This structure separates concerns and makes the extension maintainable."
        }
    
    def generate_extension_boilerplate(self, extension_name: str, 
                                      include_content_script: bool = True,
                                      include_popup: bool = True,
                                      include_background: bool = True) -> Dict[str, Any]:
        """Generate complete extension boilerplate files"""
        files = {}
        
        # Generate manifest
        manifest = {
            "manifest_version": 3,
            "name": extension_name,
            "version": "1.0.0",
            "description": f"{extension_name} - Chrome Extension",
            "icons": {
                "16": "icons/icon16.png",
                "48": "icons/icon48.png",
                "128": "icons/icon128.png"
            }
        }
        
        if include_background:
            manifest["background"] = {"service_worker": "background.js"}
            files["background.js"] = self._get_background_example()
        
        if include_popup:
            manifest["action"] = {
                "default_popup": "popup.html",
                "default_icon": {"16": "icons/icon16.png", "48": "icons/icon48.png"}
            }
            popup_files = self._get_popup_example()
            files.update({
                "popup.html": popup_files["html"],
                "popup.js": popup_files["js"],
                "popup.css": popup_files["css"]
            })
        
        if include_content_script:
            manifest["content_scripts"] = [
                {
                    "matches": ["<all_urls>"],
                    "js": ["content.js"]
                }
            ]
            files["content.js"] = self._get_content_script_example()
        
        manifest["permissions"] = ["storage", "activeTab"]
        files["manifest.json"] = json.dumps(manifest, indent=2)
        
        return {
            "extension_name": extension_name,
            "files": files,
            "instructions": [
                "1. Create a new directory for your extension",
                "2. Save each file in the appropriate location",
                "3. Create icons/ directory with required icon sizes",
                "4. Load unpacked extension in Chrome (chrome://extensions/)",
                "5. Enable Developer mode and test your extension"
            ]
        }
