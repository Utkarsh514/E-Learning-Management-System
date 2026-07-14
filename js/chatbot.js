/**
 * AI Study Chatbot — Context-aware course assistant
 * Uses keyword matching against course notes for intelligent responses
 */
const Chatbot = {
    isOpen: false,
    courseId: null,
    courseData: null,

    init(courseId, courseData) {
        this.courseId = courseId;
        this.courseData = courseData;
        this.injectUI();
        this.addWelcome();
    },

    injectUI() {
        // FAB button
        const fab = document.createElement('button');
        fab.className = 'chatbot-fab';
        fab.id = 'chatbotFab';
        fab.innerHTML = '<i class="fas fa-robot"></i><span class="badge-dot"></span>';
        fab.onclick = () => this.toggle();
        document.body.appendChild(fab);

        // Chat window
        const win = document.createElement('div');
        win.className = 'chatbot-window';
        win.id = 'chatbotWindow';
        win.innerHTML = `
            <div class="chat-header">
                <div><h6><i class="fas fa-robot me-2"></i>EduBot AI Assistant</h6><small>Ask anything about this course</small></div>
                <button class="chat-close" onclick="Chatbot.toggle()"><i class="fas fa-times"></i></button>
            </div>
            <div class="chat-messages" id="chatMessages"></div>
            <div class="chat-input-area">
                <input type="text" id="chatInput" placeholder="Ask a question..." onkeypress="if(event.key==='Enter')Chatbot.send()">
                <button onclick="Chatbot.send()"><i class="fas fa-paper-plane"></i></button>
            </div>`;
        document.body.appendChild(win);
    },

    toggle() {
        this.isOpen = !this.isOpen;
        document.getElementById('chatbotWindow').classList.toggle('open', this.isOpen);
        if (this.isOpen) document.getElementById('chatInput').focus();
    },

    addWelcome() {
        const name = this.courseData ? this.courseData.title : 'this course';
        this.addMsg('bot', `Hi! 👋 I'm EduBot, your AI study assistant. I can answer questions about <strong>${name}</strong>. Try asking me about any concept, or type <em>"topics"</em> to see what we cover!`);
    },

    addMsg(role, html) {
        const c = document.getElementById('chatMessages');
        const d = document.createElement('div');
        d.className = 'chat-msg ' + role;
        if (role === 'bot') {
            d.innerHTML = '<div class="chat-avatar">AI</div><div class="chat-bubble">' + html + '</div>';
        } else {
            d.innerHTML = '<div class="chat-bubble">' + html + '</div>';
        }
        c.appendChild(d);
        c.scrollTop = c.scrollHeight;
    },

    showTyping() {
        const c = document.getElementById('chatMessages');
        const d = document.createElement('div');
        d.className = 'chat-msg bot';
        d.id = 'typingIndicator';
        d.innerHTML = '<div class="chat-avatar">AI</div><div class="chat-bubble"><div class="typing-dots"><span></span><span></span><span></span></div></div>';
        c.appendChild(d);
        c.scrollTop = c.scrollHeight;
    },

    hideTyping() {
        const t = document.getElementById('typingIndicator');
        if (t) t.remove();
    },

    send() {
        const input = document.getElementById('chatInput');
        const q = input.value.trim();
        if (!q) return;
        input.value = '';
        this.addMsg('user', q);
        this.showTyping();
        setTimeout(() => {
            this.hideTyping();
            const answer = this.getAnswer(q);
            this.addMsg('bot', answer);
        }, 600 + Math.random() * 800);
    },

    getAnswer(question) {
        const q = question.toLowerCase();
        if (!this.courseData) return "I don't have course data loaded. Please navigate to a course page.";

        // Command: list topics
        if (q.includes('topic') && (q.includes('list') || q.includes('show') || q.includes('what') || q === 'topics')) {
            const topics = this.courseData.topics.map((t, i) => `${i + 1}. ${t.title}`).join('<br>');
            return `📋 This course covers:<br><br>${topics}<br><br>Ask me about any of these topics!`;
        }

        // Command: quiz help
        if (q.includes('quiz') || q.includes('test')) {
            const quizCount = this.courseData.topics.reduce((a, t) => a + (t.quiz ? t.quiz.length : 0), 0);
            return `📝 This course has <strong>${quizCount} quiz questions</strong> across ${this.courseData.topics.length} topics. Expand any topic and scroll down to find the quiz section. Aim for 80%+ to earn a certificate! 🎯`;
        }

        // Command: help
        if (q === 'help' || q.includes('what can you')) {
            return `I can help you with:<br>• <strong>"topics"</strong> — List all course topics<br>• <strong>"quiz"</strong> — Quiz info<br>• <strong>"summary"</strong> — Course overview<br>• <strong>"explain [concept]"</strong> — Explain a concept<br>• Or just ask any question about ${this.courseData.title}! 🚀`;
        }

        // Command: summary
        if (q.includes('summary') || q.includes('overview') || q.includes('about')) {
            return `📖 <strong>${this.courseData.title}</strong><br><br>${this.courseData.description}<br><br>⏱ Duration: ${this.courseData.duration}<br>📊 Level: ${this.courseData.level}<br>👨‍🏫 Instructor: ${this.courseData.instructor}<br>⭐ Rating: ${this.courseData.rating}`;
        }

        // Search in notes for relevant content
        const result = this.searchNotes(q);
        if (result) return result;

        // Fallback smart responses
        const fallbacks = [
            `That's a great question about <strong>${this.courseData.title}</strong>! While I don't have a specific answer in my notes, I'd recommend reviewing the study materials and watching the video lessons. 📺`,
            `I couldn't find that exact topic in the course notes, but try exploring the topics listed above — click on each one to expand the study material! 📚`,
            `Hmm, that's beyond what I have in my notes for this course. You might find the answer in the video lessons linked in each topic. Try typing <em>"topics"</em> to see what's covered! 🔍`
        ];
        return fallbacks[Math.floor(Math.random() * fallbacks.length)];
    },

    searchNotes(query) {
        const keywords = query.replace(/what|is|are|the|how|does|do|explain|tell|me|about|a|an|in|of|to|and|or|for|can|you|with/gi, '').trim().split(/\s+/).filter(w => w.length > 2);
        if (keywords.length === 0) return null;

        let bestMatch = null;
        let bestScore = 0;

        this.courseData.topics.forEach(topic => {
            const text = (topic.title + ' ' + topic.notes).toLowerCase();
            let score = 0;
            keywords.forEach(kw => {
                const regex = new RegExp(kw.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi');
                const matches = text.match(regex);
                if (matches) score += matches.length;
            });
            if (score > bestScore) {
                bestScore = score;
                bestMatch = topic;
            }
        });

        if (bestMatch && bestScore >= 2) {
            // Extract relevant sentences
            const sentences = bestMatch.notes.split(/[.\n]/).filter(s => s.trim().length > 10);
            const relevant = sentences.filter(s => {
                const sl = s.toLowerCase();
                return keywords.some(kw => sl.includes(kw));
            }).slice(0, 4);

            if (relevant.length > 0) {
                const excerpt = relevant.map(s => '• ' + s.replace(/\*\*/g, '').replace(/`/g, '').replace(/\\n/g, ' ').trim()).join('<br>');
                return `📘 From <strong>"${bestMatch.title}"</strong>:<br><br>${excerpt}<br><br><em>💡 Expand this topic above for full study notes and video!</em>`;
            }

            return `I found relevant content in <strong>"${bestMatch.title}"</strong>. Click on that topic above to see the full study notes! 📖`;
        }
        return null;
    }
};
