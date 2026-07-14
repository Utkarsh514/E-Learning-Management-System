/**
 * Dark Mode + Text-to-Speech + Font Size Controls
 */
const DarkMode = {
    KEY: 'edulearners_theme',
    init() {
        const saved = localStorage.getItem(this.KEY) || 'light';
        document.documentElement.setAttribute('data-theme', saved);
        this.injectToggle();
    },
    toggle() {
        const current = document.documentElement.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem(this.KEY, next);
        const btn = document.getElementById('themeToggleBtn');
        if (btn) btn.innerHTML = next === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
    },
    injectToggle() {
        const btn = document.createElement('button');
        btn.className = 'theme-toggle';
        btn.id = 'themeToggleBtn';
        const theme = document.documentElement.getAttribute('data-theme');
        btn.innerHTML = theme === 'dark' ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
        btn.onclick = () => this.toggle();
        btn.title = 'Toggle Dark Mode';
        document.body.appendChild(btn);
    }
};

const TTS = {
    speaking: false,
    synth: window.speechSynthesis,
    speak(text, btn) {
        if (this.speaking) { this.synth.cancel(); this.speaking = false; if (btn) btn.classList.remove('speaking'); btn.innerHTML = '<i class="fas fa-volume-up me-1"></i>Listen'; return; }
        const clean = text.replace(/\*\*/g, '').replace(/`/g, '').replace(/```[\s\S]*?```/g, '').replace(/<[^>]*>/g, '').replace(/\\n/g, '. ').replace(/\n/g, '. ').substring(0, 3000);
        const utter = new SpeechSynthesisUtterance(clean);
        utter.rate = 0.95; utter.pitch = 1; utter.lang = 'en-US';
        const voices = this.synth.getVoices();
        const preferred = voices.find(v => v.name.includes('Google') && v.lang.startsWith('en')) || voices.find(v => v.lang.startsWith('en'));
        if (preferred) utter.voice = preferred;
        utter.onend = () => { this.speaking = false; if (btn) { btn.classList.remove('speaking'); btn.innerHTML = '<i class="fas fa-volume-up me-1"></i>Listen'; } };
        this.speaking = true;
        if (btn) { btn.classList.add('speaking'); btn.innerHTML = '<i class="fas fa-stop me-1"></i>Stop'; }
        this.synth.speak(utter);
    }
};

const FontSize = {
    KEY: 'edulearners_fontsize',
    current: 100,
    init() { this.current = parseInt(localStorage.getItem(this.KEY) || '100'); document.documentElement.style.fontSize = this.current + '%'; },
    change(delta) { this.current = Math.max(80, Math.min(130, this.current + delta)); document.documentElement.style.fontSize = this.current + '%'; localStorage.setItem(this.KEY, this.current); }
};

document.addEventListener('DOMContentLoaded', () => { DarkMode.init(); FontSize.init(); });
