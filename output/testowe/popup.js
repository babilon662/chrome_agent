// popup.js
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
});