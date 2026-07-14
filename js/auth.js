/**
 * Auth Module — Supabase-based authentication
 * Handles signup, login, logout, and session management
 */

const Auth = {

  /** Sign up a new user */
  async signUp(data) {
    try {
      const { data: authData, error } = await sb.auth.signUp({
        email: data.email,
        password: data.password,
        options: {
          data: {
            full_name: data.name,
            role: data.role,
            expertise: data.expertise || '',
            bio: data.bio || ''
          }
        }
      });

      if (error) {
        return { success: false, message: error.message };
      }

      return { success: true, message: 'Account created successfully!' };
    } catch (err) {
      return { success: false, message: 'Something went wrong. Try again.' };
    }
  },

  /** Login with email and password */
  async login(email, password) {
    try {
      const { data, error } = await sb.auth.signInWithPassword({
        email,
        password
      });

      if (error) {
        return { success: false, message: error.message };
      }

      return { success: true, user: data.user };
    } catch (err) {
      return { success: false, message: 'Something went wrong. Try again.' };
    }
  },

  /** Logout the current user */
  async logout() {
    if (confirm('Are you sure you want to log out?')) {
      await sb.auth.signOut();
      window.location.href = 'index.html';
    }
  },

  /** Get the currently logged-in user's profile */
  async getCurrentUser() {
    try {
      const { data: { user } } = await sb.auth.getUser();
      if (!user) return null;

      // Fetch the profile from the profiles table
      const { data: profile } = await sb
        .from('profiles')
        .select('*')
        .eq('id', user.id)
        .single();

      if (profile) {
        return { ...profile, email: user.email };
      }

      // Fallback if profile not found yet (race condition on first signup)
      return {
        id: user.id,
        email: user.email,
        full_name: user.user_metadata?.full_name || 'User',
        role: user.user_metadata?.role || 'student',
        expertise: user.user_metadata?.expertise || '',
        bio: user.user_metadata?.bio || ''
      };
    } catch (err) {
      return null;
    }
  },

  /** Check if a user is logged in (quick check using session) */
  async isLoggedIn() {
    const { data: { session } } = await sb.auth.getSession();
    return !!session;
  },

  /** Redirect to dashboard based on role */
  async goToDashboard() {
    const user = await this.getCurrentUser();
    if (!user) return;
    if (user.role === 'teacher') {
      window.location.href = 'teacher-dashboard.html';
    } else {
      window.location.href = 'student-dashboard.html';
    }
  },

  /** Protect a dashboard page — redirect to login if not authenticated */
  async requireAuth(requiredRole) {
    const user = await this.getCurrentUser();
    if (!user) {
      window.location.href = 'login.html';
      return null;
    }
    if (requiredRole && user.role !== requiredRole) {
      await this.goToDashboard();
      return null;
    }
    return user;
  },

  /** Get initials from a full name */
  getInitials(name) {
    if (!name) return '??';
    return name.split(' ').map(n => n[0]).join('').toUpperCase().substring(0, 2);
  }
};

/**
 * Update the global topbar and sidebar dynamically based on login state.
 */
async function updateNavbarAuth() {
  const user = await Auth.getCurrentUser();
  const topbarUserArea = document.querySelector('.dash-user');
  const sidebarLogout = document.querySelector('.sidebar-logout');

  if (topbarUserArea) {
    if (user) {
      topbarUserArea.innerHTML = `
        <a href="${user.role === 'teacher' ? 'teacher-dashboard.html' : 'student-dashboard.html'}" style="text-decoration:none;display:flex;align-items:center;gap:14px;">
            <div class="user-avatar" id="userAvatar">${Auth.getInitials(user.full_name)}</div>
            <div class="user-info d-none d-sm-block">
                <div class="user-name" id="userName" style="font-weight:700;color:#181d38;font-size:0.95rem;">${user.full_name}</div>
                <div class="user-role" style="font-size:0.75rem;color:#9ba5b3;text-transform:uppercase;">${user.role.charAt(0).toUpperCase() + user.role.slice(1)}</div>
            </div>
        </a>
      `;
    } else {
      topbarUserArea.innerHTML = `
        <a href="login.html" class="btn btn-primary py-2 px-4 d-none d-lg-block" style="border-radius:10px;">Join Now<i class="fa fa-arrow-right ms-3"></i></a>
        <a href="login.html" class="btn btn-primary d-lg-none" style="border-radius:8px;padding:8px 16px;">Login</a>
      `;
    }
  }

  if (sidebarLogout) {
    if (user) {
      sidebarLogout.style.display = 'flex';
    } else {
      sidebarLogout.style.display = 'none';
    }
  }

  // Handle active states of sidebar links
  const currentPath = window.location.pathname.split('/').pop() || 'index.html';
  const urlParams = new URLSearchParams(window.location.search);
  const courseId = urlParams.get('id');

  const sidebarLinks = document.querySelectorAll('.sidebar-link');
  sidebarLinks.forEach(link => {
      link.classList.remove('active');
      const href = link.getAttribute('href');
      if (courseId && href.includes(`id=${courseId}`)) {
          link.classList.add('active');
      } else if (!courseId && href === currentPath) {
          link.classList.add('active');
      }
  });
}

// Run navbar update on DOM ready
document.addEventListener('DOMContentLoaded', updateNavbarAuth);
