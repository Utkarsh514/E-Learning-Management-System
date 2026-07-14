import os
import re

files = [
    'index.html', 'courses.html', 'course.html', 'about.html',
    'contact.html', 'testimonial.html',
    'student-dashboard.html', 'teacher-dashboard.html'
]

for filename in files:
    if not os.path.exists(filename):
        print(f"SKIP {filename}")
        continue
    with open(filename, 'r') as f:
        content = f.read()

    changed = False

    # 1. Add collapse button after sidebar-brand closing </a> tag (if not already present)
    if 'sidebar-collapse-btn' not in content:
        content = content.replace(
            '</a>\n        <div class="sidebar-nav">',
            '</a>\n        <button class="sidebar-collapse-btn" onclick="collapseSidebar()" title="Collapse sidebar"><i class="fas fa-bars"></i></button>\n        <div class="sidebar-nav">'
        )
        # Also try \r\n line endings
        content = content.replace(
            '</a>\r\n        <div class="sidebar-nav">',
            '</a>\r\n        <button class="sidebar-collapse-btn" onclick="collapseSidebar()" title="Collapse sidebar"><i class="fas fa-bars"></i></button>\r\n        <div class="sidebar-nav">'
        )
        changed = True

    # 2. Wrap sidebar link text in <span> tags for collapse hiding
    # Pattern: </i> Text</a>  ->  </i> <span>Text</span></a>
    pattern = r'(class="sidebar-link[^"]*"><i class="[^"]+"></i>)\s+([^<]+)</a>'
    def wrap_text(m):
        return f'{m.group(1)} <span>{m.group(2).strip()}</span></a>'

    new_content = re.sub(pattern, wrap_text, content)
    if new_content != content:
        content = new_content
        changed = True

    # 3. Wrap logout button text in <span>
    if '<span>Log Out</span>' not in content:
        content = content.replace(
            '<i class="fas fa-sign-out-alt"></i> Log Out</button>',
            '<i class="fas fa-sign-out-alt"></i> <span>Log Out</span></button>'
        )
        changed = True

    # 4. Add collapseSidebar function if toggleSidebar exists but collapseSidebar doesn't
    if 'function toggleSidebar()' in content and 'function collapseSidebar()' not in content:
        content = content.replace(
            'function toggleSidebar()',
            '''function collapseSidebar() {
            document.body.classList.toggle('sidebar-collapsed');
            localStorage.setItem('sidebarCollapsed', document.body.classList.contains('sidebar-collapsed'));
        }
        // Restore collapsed state on load
        if (localStorage.getItem('sidebarCollapsed') === 'true') {
            document.body.classList.add('sidebar-collapsed');
        }
        function toggleSidebar()'''
        )
        changed = True

    if changed:
        with open(filename, 'w') as f:
            f.write(content)
        print(f"Updated {filename}")
    else:
        print(f"No changes needed for {filename}")
