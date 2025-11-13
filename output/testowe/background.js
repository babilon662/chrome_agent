// background.js - Service Worker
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
}