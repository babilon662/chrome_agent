// content.js - Runs on web pages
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
});