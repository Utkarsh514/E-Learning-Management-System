/**
 * Gamification Module — XP, Badges, Streaks & Leaderboard
 * Stored in localStorage for persistence
 */
const Gamification = {
    STORAGE_KEY: 'edulearners_gamification',

    defaults() {
        return { xp: 0, level: 1, badges: [], streak: 0, lastVisit: null, quizScores: {}, completedTopics: [], leaderboard: [
            { name: 'Arjun Patel', xp: 1250, badges: 8 },
            { name: 'Priya Sharma', xp: 980, badges: 6 },
            { name: 'Rahul Verma', xp: 870, badges: 5 },
            { name: 'Sneha Gupta', xp: 720, badges: 4 },
            { name: 'Vikash Kumar', xp: 650, badges: 3 }
        ]};
    },

    getData() {
        const d = localStorage.getItem(this.STORAGE_KEY);
        return d ? JSON.parse(d) : this.defaults();
    },

    save(data) {
        localStorage.setItem(this.STORAGE_KEY, JSON.stringify(data));
    },

    addXP(amount, reason) {
        const data = this.getData();
        data.xp += amount;
        const newLevel = Math.floor(data.xp / 200) + 1;
        const leveledUp = newLevel > data.level;
        data.level = newLevel;
        this.save(data);
        this.showToast('xp', `+${amount} XP — ${reason}`);
        if (leveledUp) {
            setTimeout(() => this.showToast('badge-t', `🎉 Level Up! You are now Level ${newLevel}`), 800);
        }
        return data;
    },

    completeTopic(courseId, topicIdx) {
        const data = this.getData();
        const key = `${courseId}_${topicIdx}`;
        if (!data.completedTopics.includes(key)) {
            data.completedTopics.push(key);
            this.save(data);
            this.addXP(10, 'Topic Completed');
            this.checkBadges();
        }
    },

    recordQuiz(courseId, topicIdx, score, total) {
        const data = this.getData();
        const key = `${courseId}_t${topicIdx}`;
        data.quizScores[key] = { score, total, pct: Math.round(score / total * 100), date: new Date().toISOString() };
        this.save(data);
        const pct = Math.round(score / total * 100);
        if (pct === 100) this.addXP(50, 'Perfect Quiz Score!');
        else if (pct >= 80) this.addXP(25, 'Quiz Passed');
        else this.addXP(10, 'Quiz Attempted');
        this.checkBadges();
    },

    updateStreak() {
        const data = this.getData();
        const today = new Date().toDateString();
        if (data.lastVisit !== today) {
            const yesterday = new Date(Date.now() - 86400000).toDateString();
            data.streak = (data.lastVisit === yesterday) ? data.streak + 1 : 1;
            data.lastVisit = today;
            this.save(data);
            if (data.streak >= 3) this.checkBadges();
        }
    },

    BADGE_DEFS: [
        { id: 'first_topic', name: 'First Step', icon: '🚀', desc: 'Complete your first topic', check: d => d.completedTopics.length >= 1 },
        { id: 'five_topics', name: 'Knowledge Seeker', icon: '📚', desc: 'Complete 5 topics', check: d => d.completedTopics.length >= 5 },
        { id: 'ten_topics', name: 'Scholar', icon: '🎓', desc: 'Complete 10 topics', check: d => d.completedTopics.length >= 10 },
        { id: 'quiz_master', name: 'Quiz Master', icon: '🧠', desc: 'Score 100% on any quiz', check: d => Object.values(d.quizScores).some(q => q.pct === 100) },
        { id: 'five_quizzes', name: 'Quiz Pro', icon: '⚡', desc: 'Complete 5 quizzes', check: d => Object.keys(d.quizScores).length >= 5 },
        { id: 'streak_3', name: 'On Fire', icon: '🔥', desc: '3-day learning streak', check: d => d.streak >= 3 },
        { id: 'streak_7', name: 'Dedicated', icon: '💪', desc: '7-day learning streak', check: d => d.streak >= 7 },
        { id: 'xp_500', name: 'Rising Star', icon: '⭐', desc: 'Earn 500 XP', check: d => d.xp >= 500 },
        { id: 'xp_1000', name: 'Champion', icon: '🏆', desc: 'Earn 1000 XP', check: d => d.xp >= 1000 },
    ],

    checkBadges() {
        const data = this.getData();
        let newBadge = false;
        this.BADGE_DEFS.forEach(b => {
            if (!data.badges.includes(b.id) && b.check(data)) {
                data.badges.push(b.id);
                newBadge = true;
                setTimeout(() => this.showToast('badge-t', `🏅 Badge Earned: ${b.name}!`), 400);
            }
        });
        if (newBadge) this.save(data);
    },

    getLeaderboard() {
        const data = this.getData();
        const user = Auth ? Auth.getCurrentUser() : null;
        const name = user ? user.name : 'You';
        const combined = [...data.leaderboard, { name, xp: data.xp, badges: data.badges.length, isYou: true }];
        combined.sort((a, b) => b.xp - a.xp);
        return combined.slice(0, 8);
    },

    showToast(type, msg) {
        let c = document.querySelector('.toast-container');
        if (!c) { c = document.createElement('div'); c.className = 'toast-container'; document.body.appendChild(c); }
        const icons = { success: '✅', xp: '⚡', 'badge-t': '🏅', info: 'ℹ️' };
        const t = document.createElement('div');
        t.className = 'toast-item';
        t.innerHTML = `<div class="toast-icon ${type}">${icons[type] || '📢'}</div><div>${msg}</div>`;
        c.appendChild(t);
        setTimeout(() => { t.classList.add('hide'); setTimeout(() => t.remove(), 300); }, 3500);
    }
};

// Update streak on page load
Gamification.updateStreak();
