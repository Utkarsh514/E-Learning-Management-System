import os, re

files = [
    'index.html', 'courses.html', 'course.html', 'about.html',
    'contact.html', 'testimonial.html', 'teacher-dashboard.html', 'analytics.html'
]

for filename in files:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r') as f:
        content = f.read()

    # Remove courses section (label + 4 links) - handle both with and without <span> tags
    # Pattern 1: with <span> tags
    content = re.sub(
        r'\n\s*<div class="sidebar-label">Courses</div>\s*\n'
        r'\s*<a href="course\.html\?id=html"[^\n]*\n'
        r'\s*<a href="course\.html\?id=css"[^\n]*\n'
        r'\s*<a href="course\.html\?id=javascript"[^\n]*\n'
        r'\s*<a href="course\.html\?id=python"[^\n]*\n',
        '\n',
        content
    )

    # Add Analytics link after All Courses if not already there
    if 'analytics.html' not in content:
        # Try with <span> tags
        content = content.replace(
            '<a href="courses.html" class="sidebar-link"><i class="fas fa-book-open"></i> <span>All Courses</span></a>',
            '<a href="courses.html" class="sidebar-link"><i class="fas fa-book-open"></i> <span>All Courses</span></a>\n            <a href="analytics.html" class="sidebar-link"><i class="fas fa-chart-line"></i> <span>Analytics</span></a>'
        )
        # Try without <span> tags
        content = content.replace(
            '<a href="courses.html" class="sidebar-link"><i class="fas fa-book-open"></i> All Courses</a>',
            '<a href="courses.html" class="sidebar-link"><i class="fas fa-book-open"></i> All Courses</a>\n            <a href="analytics.html" class="sidebar-link"><i class="fas fa-chart-line"></i> Analytics</a>'
        )

    with open(filename, 'w') as f:
        f.write(content)
    print(f"Updated {filename}")
