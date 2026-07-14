import os
import re

files = ['index.html', 'courses.html', 'course.html', 'about.html', 'contact.html', 'testimonial.html']

sidebar_html = """    <!-- Sidebar -->
    <nav class="dash-sidebar" id="dashSidebar">
        <a href="index.html" class="sidebar-brand">
            <img src="img/icon.png" alt="Logo">
            <span>Edu<em>Learners</em></span>
        </a>
        <div class="sidebar-nav">
            <div class="sidebar-label">Main</div>
            <a href="student-dashboard.html" class="sidebar-link"><i class="fas fa-th-large"></i> Dashboard</a>
            <a href="index.html" class="sidebar-link"><i class="fas fa-home"></i> Home</a>
            <a href="courses.html" class="sidebar-link"><i class="fas fa-book-open"></i> All Courses</a>

            <div class="sidebar-label">Courses</div>
            <a href="course.html?id=html" class="sidebar-link"><i class="fab fa-html5"></i> HTML</a>
            <a href="course.html?id=css" class="sidebar-link"><i class="fab fa-css3-alt"></i> CSS</a>
            <a href="course.html?id=javascript" class="sidebar-link"><i class="fab fa-js-square"></i> JavaScript</a>
            <a href="course.html?id=python" class="sidebar-link"><i class="fab fa-python"></i> Python</a>

            <div class="sidebar-label">Pages</div>
            <a href="about.html" class="sidebar-link"><i class="fas fa-info-circle"></i> About Us</a>
            <a href="contact.html" class="sidebar-link"><i class="fas fa-envelope"></i> Contact</a>
        </div>
        <div class="sidebar-footer">
            <button class="sidebar-logout" onclick="Auth.logout()"><i class="fas fa-sign-out-alt"></i> Log Out</button>
        </div>
    </nav>

    <!-- Mobile overlay -->
    <div class="sidebar-overlay" id="sidebarOverlay" onclick="toggleSidebar()"></div>

    <div class="main-wrapper">
    <!-- Top Bar -->
    <div class="dash-topbar">
        <div style="display:flex;align-items:center;">
            <button class="sidebar-toggle" onclick="toggleSidebar()"><i class="fas fa-bars"></i></button>
            <span style="font-weight:700;color:#181d38;font-size:1.1rem;margin-left:10px;" id="topbarTitle">Edu Learners</span>
        </div>
        <div class="dash-user">
            <!-- Dynamic User/Login area populated by js/auth.js -->
        </div>
    </div>"""

script_html = """    </div>
    <script>
        function toggleSidebar() {
            document.getElementById('dashSidebar').classList.toggle('open');
            document.getElementById('sidebarOverlay').classList.toggle('show');
        }
    </script>
</body>"""

for filename in files:
    if not os.path.exists(filename):
        print(f"{filename} not found.")
        continue
    with open(filename, 'r') as f:
        content = f.read()

    if '<body class="dash-body">' not in content:
        content = content.replace('<body>', '<body class="dash-body">')

    pattern = re.compile(r'<!-- Navbar Start -->.*?<!-- Navbar End -->', re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(sidebar_html, content)
    
    if 'toggleSidebar' not in content:
        content = content.replace('</body>', script_html)

    with open(filename, 'w') as f:
        f.write(content)
    print(f"Updated {filename}")
