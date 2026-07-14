/**
 * Certificate Generator — Creates downloadable PDF certificates
 * Uses jsPDF (loaded via CDN) for PDF generation
 */
const Certificate = {
    generate(studentName, courseName, score, date) {
        if (typeof jspdf === 'undefined' && typeof window.jspdf === 'undefined') {
            alert('PDF library is loading. Please try again in a moment.');
            return;
        }
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF('landscape', 'mm', 'a4');
        const w = 297, h = 210;
        const certId = 'EDU-' + Date.now().toString(36).toUpperCase() + '-' + Math.random().toString(36).substring(2, 6).toUpperCase();

        // Background
        doc.setFillColor(253, 246, 236);
        doc.rect(0, 0, w, h, 'F');

        // Border
        doc.setDrawColor(240, 180, 100);
        doc.setLineWidth(3);
        doc.rect(10, 10, w - 20, h - 20);
        doc.setDrawColor(200, 160, 90);
        doc.setLineWidth(0.5);
        doc.setLineDashPattern([3, 2], 0);
        doc.rect(15, 15, w - 30, h - 30);
        doc.setLineDashPattern([], 0);

        // Corner decorations
        const corners = [[20, 20], [w - 20, 20], [20, h - 20], [w - 20, h - 20]];
        doc.setFillColor(251, 135, 63);
        corners.forEach(([cx, cy]) => { doc.circle(cx, cy, 3, 'F'); });

        // Logo
        doc.setFontSize(22);
        doc.setFont('helvetica', 'bold');
        doc.setTextColor(251, 135, 63);
        doc.text('Edu', w / 2 - 18, 38);
        doc.setTextColor(24, 29, 56);
        doc.text('Learners', w / 2, 38);

        // Title
        doc.setFontSize(32);
        doc.setFont('times', 'bold');
        doc.setTextColor(24, 29, 56);
        doc.text('Certificate of Completion', w / 2, 58, { align: 'center' });

        // Decorative line
        doc.setDrawColor(251, 135, 63);
        doc.setLineWidth(1);
        doc.line(w / 2 - 50, 63, w / 2 + 50, 63);

        // Subtitle
        doc.setFontSize(12);
        doc.setFont('helvetica', 'normal');
        doc.setTextColor(100, 110, 130);
        doc.text('This is to certify that', w / 2, 78, { align: 'center' });

        // Student name
        doc.setFontSize(28);
        doc.setFont('times', 'bolditalic');
        doc.setTextColor(251, 135, 63);
        doc.text(studentName, w / 2, 95, { align: 'center' });

        // Name underline
        const nameWidth = doc.getTextWidth(studentName);
        doc.setDrawColor(251, 135, 63);
        doc.setLineWidth(0.8);
        doc.line(w / 2 - nameWidth / 2, 98, w / 2 + nameWidth / 2, 98);

        // Course completion text
        doc.setFontSize(12);
        doc.setFont('helvetica', 'normal');
        doc.setTextColor(100, 110, 130);
        doc.text('has successfully completed the course', w / 2, 112, { align: 'center' });

        // Course name
        doc.setFontSize(20);
        doc.setFont('helvetica', 'bold');
        doc.setTextColor(24, 29, 56);
        doc.text(courseName, w / 2, 126, { align: 'center' });

        // Score
        doc.setFontSize(12);
        doc.setFont('helvetica', 'normal');
        doc.setTextColor(39, 174, 96);
        doc.text(`with a score of ${score}%`, w / 2, 138, { align: 'center' });

        // Date
        doc.setFontSize(10);
        doc.setTextColor(140, 150, 165);
        doc.text(`Date: ${date}`, w / 2 - 40, 158);
        doc.text(`Certificate ID: ${certId}`, w / 2 - 40, 165);

        // Signature line
        doc.setDrawColor(180, 180, 180);
        doc.setLineWidth(0.5);
        doc.line(w / 2 + 30, 160, w / 2 + 90, 160);
        doc.setFontSize(9);
        doc.setTextColor(140, 150, 165);
        doc.text('Course Instructor', w / 2 + 60, 166, { align: 'center' });

        // Footer
        doc.setFontSize(8);
        doc.setTextColor(180, 180, 180);
        doc.text('Powered by Edu Learners — www.edulearners.com', w / 2, h - 18, { align: 'center' });

        // Save
        doc.save(`Certificate_${courseName.replace(/\s+/g, '_')}.pdf`);

        // Store certificate
        const certs = JSON.parse(localStorage.getItem('edulearners_certificates') || '[]');
        certs.push({ id: certId, student: studentName, course: courseName, score, date, createdAt: new Date().toISOString() });
        localStorage.setItem('edulearners_certificates', JSON.stringify(certs));

        return certId;
    },

    showModal(studentName, courseName, score) {
        const date = new Date().toLocaleDateString('en-IN', { year: 'numeric', month: 'long', day: 'numeric' });
        const certId = 'EDU-' + Date.now().toString(36).toUpperCase();

        let overlay = document.getElementById('certOverlay');
        if (!overlay) {
            overlay = document.createElement('div');
            overlay.className = 'cert-modal-overlay';
            overlay.id = 'certOverlay';
            document.body.appendChild(overlay);
        }

        overlay.innerHTML = `
            <div class="cert-modal">
                <div class="cert-preview">
                    <div class="cert-logo">🎓 Edu<span style="color:#fb873f;">Learners</span></div>
                    <div class="cert-title">Certificate of Completion</div>
                    <div class="cert-subtitle">This is to certify that</div>
                    <div class="cert-name">${studentName}</div>
                    <div class="cert-subtitle">has successfully completed</div>
                    <div class="cert-course">${courseName}</div>
                    <div class="cert-subtitle" style="color:#27ae60;font-weight:700;">Score: ${score}%</div>
                    <div class="cert-date">${date}</div>
                    <div class="cert-id">ID: ${certId}</div>
                </div>
                <div class="cert-actions">
                    <button class="cert-download" onclick="Certificate.generate('${studentName.replace(/'/g, "\\'")}','${courseName.replace(/'/g, "\\'")}',${score},'${date}');"><i class="fas fa-download me-2"></i>Download PDF</button>
                    <button class="cert-close-btn" onclick="document.getElementById('certOverlay').classList.remove('show')">Close</button>
                </div>
            </div>`;
        overlay.classList.add('show');
    }
};
