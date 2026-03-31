// Configuration
const API_BASE_URL = 'http://localhost:5000/api';
const USER_ID = 1; // Default user ID

let currentConversationId = null;
let currentEmotion = null;

// DOM Elements
const newChatBtn = document.getElementById('newChatBtn');
const sendBtn = document.getElementById('sendBtn');
const messageInput = document.getElementById('messageInput');
const messagesContainer = document.getElementById('messagesContainer');
const conversationsList = document.getElementById('conversationsList');
const conversationTitle = document.getElementById('conversationTitle');
const toggleStatsBtn = document.getElementById('toggleStats');
const statsPanel = document.getElementById('statsPanel');
const closeStatsBtn = document.getElementById('closeStats');
const moodModal = document.getElementById('moodModal');
const moodBtns = document.querySelectorAll('.mood-btn');
const intensitySlider = document.getElementById('intensitySlider');
const intensityValue = document.getElementById('intensityValue');

// Event Listeners
newChatBtn.addEventListener('click', startNewConversation);
sendBtn.addEventListener('click', sendMessage);
messageInput.addEventListener('keydown', handleMessageInputKeydown);
toggleStatsBtn.addEventListener('click', toggleStatistics);
closeStatsBtn.addEventListener('click', toggleStatistics);
moodBtns.forEach(btn => {
    btn.addEventListener('click', handleMoodButtonClick);
});
intensitySlider.addEventListener('input', updateIntensityValue);

// Functions
function startNewConversation() {
    fetch(`${API_BASE_URL}/chat/start`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            user_id: USER_ID,
            title: `对话 ${new Date().toLocaleString()}`
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            currentConversationId = data.conversation_id;
            messagesContainer.innerHTML = '';
            messageInput.value = '';
            conversationTitle.textContent = '新建对话';
            loadConversations();
            addWelcomeMessage();
        }
    })
    .catch(error => {
        console.error('Error starting conversation:', error);
        showNotification('Failed to start conversation', 'error');
    });
}

function sendMessage() {
    const message = messageInput.value.trim();
    if (!message || !currentConversationId) return;

    // Add user message to UI
    addMessageToUI(message, 'user');
    messageInput.value = '';
    sendBtn.disabled = true;

    // Send message to API
    fetch(`${API_BASE_URL}/chat/message`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            conversation_id: currentConversationId,
            message: message
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            addMessageToUI(data.ai_response.content, 'assistant');
        } else {
            showNotification('Error sending message', 'error');
        }
    })
    .catch(error => {
        console.error('Error sending message:', error);
        showNotification('Failed to send message', 'error');
    })
    .finally(() => {
        sendBtn.disabled = false;
        messageInput.focus();
    });
}

function addMessageToUI(content, role) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    // Try to parse as markdown for AI responses, plain text for user messages
    let htmlContent;
    if (role === 'assistant') {
        try {
            // Configure marked options for better rendering
            marked.setOptions({
                breaks: true,
                gfm: true
            });
            const markedHtml = marked.parse(content);
            // Sanitize HTML to prevent XSS attacks
            htmlContent = DOMPurify.sanitize(markedHtml);
        } catch (e) {
            // Fallback to plain text if markdown parsing fails
            htmlContent = `<p>${escapeHtml(content)}</p>`;
        }
    } else {
        // User messages are displayed as plain text
        htmlContent = `<p>${escapeHtml(content)}</p>`;
    }
    
    messageDiv.innerHTML = `<div class="message-content">${htmlContent}</div>`;
    
    // Remove welcome message on first real message
    const welcome = messagesContainer.querySelector('.welcome-message');
    if (welcome) welcome.remove();
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function handleMessageInputKeydown(e) {
    if (e.key === 'Enter' && e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
}

function loadConversations() {
    fetch(`${API_BASE_URL}/chat/conversations/${USER_ID}`)
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            conversationsList.innerHTML = '';
            data.conversations.forEach(conv => {
                const li = document.createElement('li');
                li.textContent = conv.title || 'Unnamed Conversation';
                li.dataset.id = conv.id;
                if (conv.id === currentConversationId) {
                    li.classList.add('active');
                }
                li.addEventListener('click', () => loadConversation(conv.id, conv.title));
                conversationsList.appendChild(li);
            });
        }
    })
    .catch(error => console.error('Error loading conversations:', error));
}

function loadConversation(conversationId, title) {
    currentConversationId = conversationId;
    conversationTitle.textContent = title;
    messagesContainer.innerHTML = '';
    messageInput.value = '';

    fetch(`${API_BASE_URL}/chat/history/${conversationId}`)
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            data.messages.forEach(msg => {
                addMessageToUI(msg.content, msg.role);
            });
        }
    })
    .catch(error => console.error('Error loading conversation:', error));

    // Update active state in sidebar
    document.querySelectorAll('.conversations-list li').forEach(li => {
        li.classList.remove('active');
    });
    document.querySelector(`.conversations-list li[data-id="${conversationId}"]`)?.classList.add('active');
}

function handleMoodButtonClick(e) {
    currentEmotion = e.target.dataset.emotion;
    document.getElementById('intensitySlider').value = 5;
    updateIntensityValue();
    moodModal.classList.remove('hidden');
}

function updateIntensityValue() {
    intensityValue.textContent = intensitySlider.value;
}

function submitMood() {
    const intensity = parseInt(intensitySlider.value);
    const notes = document.getElementById('moodNotes').value;

    fetch(`${API_BASE_URL}/mood/log`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            user_id: USER_ID,
            emotion: currentEmotion,
            intensity: intensity,
            notes: notes
        })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            closeMoodModal();
            showNotification('心情已记录', 'success');
            loadMoodStats();
        }
    })
    .catch(error => {
        console.error('Error logging mood:', error);
        showNotification('Failed to log mood', 'error');
    });
}

function closeMoodModal() {
    moodModal.classList.add('hidden');
    document.getElementById('moodNotes').value = '';
}

function toggleStatistics() {
    statsPanel.classList.toggle('hidden');
    if (!statsPanel.classList.contains('hidden')) {
        loadMoodStats();
    }
}

function loadMoodStats() {
    fetch(`${API_BASE_URL}/mood/stats/${USER_ID}?days=7`)
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            document.getElementById('todayMoodCount').textContent = data.total_entries;
            document.getElementById('avgIntensity').textContent = data.average_intensity;
            
            const emotionDist = data.emotion_distribution;
            const topEmotion = Object.keys(emotionDist).reduce((a, b) => 
                emotionDist[a] > emotionDist[b] ? a : b, Object.keys(emotionDist)[0]
            );
            document.getElementById('topEmotion').textContent = topEmotion || '-';
            
            // Display emotion chart
            const chartDiv = document.getElementById('emotionChart');
            chartDiv.innerHTML = '<h4>心情分布</h4>';
            Object.entries(emotionDist).forEach(([emotion, count]) => {
                const bar = document.createElement('div');
                bar.style.marginBottom = '8px';
                bar.innerHTML = `
                    <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                        <span>${emotion}</span>
                        <span>${count}</span>
                    </div>
                    <div style="width: 100%; height: 8px; background-color: #e5e7eb; border-radius: 4px;">
                        <div style="height: 100%; width: ${(count / Math.max(...Object.values(emotionDist))) * 100}%; background-color: var(--primary-color); border-radius: 4px;"></div>
                    </div>
                `;
                chartDiv.appendChild(bar);
            });
        }
    })
    .catch(error => console.error('Error loading mood stats:', error));
}

function addWelcomeMessage() {
    const welcome = document.createElement('div');
    welcome.className = 'welcome-message';
    welcome.innerHTML = `
        <h3>欢迎来到MindCare心理健康助手</h3>
        <p>我是你的AI心理健康支持助手。无论你遇到什么挑战，我都在这里倾听和支持你。</p>
        <p>请告诉我你现在的感受...</p>
    `;
    messagesContainer.appendChild(welcome);
}

function showNotification(message, type = 'info') {
    // Simple notification (can be enhanced with a toast library)
    console.log(`[${type.toUpperCase()}] ${message}`);
}

function escapeHtml(unsafe) {
    return unsafe
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    startNewConversation();
    loadConversations();
});
