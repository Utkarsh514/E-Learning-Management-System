import os, re

files = [
    'index.html', 'courses.html', 'course.html', 'about.html',
    'contact.html', 'testimonial.html',
    'student-dashboard.html', 'teacher-dashboard.html', 'analytics.html'
]

for filename in files:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r') as f:
        content = f.read()

    # Remove the COURSES label and the 4 course links
    # Pattern: sidebar-label COURSES + 4 sidebar-link lines for individual courses
    content = re.sub(
        r'\s*<div class="sidebar-label">Courses</div>\s*'
        r'<a href="course\.html\?id=html"[^<]*</a>\s*'
        r'<a href="course\.html\?id=css"[^<]*</a>\s*'
        r'<a href="course\.html\?id=javascript"[^<]*</a>\s*'
        r'<a href="course\.html\?id=python"[^<]*</a>',
        '',
        content
    )

    with open(filename, 'w') as f:
        f.write(content)
    print(f"Updated {filename}")
