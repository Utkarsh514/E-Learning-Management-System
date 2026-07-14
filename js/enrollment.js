/**
 * Enrollment Module — handles course enrollment via Supabase
 */
const Enrollment = {

  /** Enroll the current user in a course */
  async enroll(courseId) {
    const { data: { user } } = await sb.auth.getUser();
    if (!user) {
      window.location.href = 'login.html';
      return { success: false, message: 'Please log in first.' };
    }

    const { data, error } = await sb
      .from('enrollments')
      .insert({ user_id: user.id, course_id: courseId })
      .select()
      .single();

    if (error) {
      if (error.code === '23505') {
        return { success: false, message: 'You are already enrolled in this course!' };
      }
      return { success: false, message: error.message };
    }

    return { success: true, message: 'Successfully enrolled!', data };
  },

  /** Update progress for an enrollment */
  async updateProgress(courseId, progress) {
    const { data: { user } } = await sb.auth.getUser();
    if (!user) return;

    const updateData = { progress };
    if (progress >= 100) {
      updateData.status = 'completed';
      updateData.completed_at = new Date().toISOString();
    }

    await sb
      .from('enrollments')
      .update(updateData)
      .eq('user_id', user.id)
      .eq('course_id', courseId);
  },

  /** Get all enrollments for the current user */
  async getMyEnrollments() {
    const { data: { user } } = await sb.auth.getUser();
    if (!user) return [];

    const { data, error } = await sb
      .from('enrollments')
      .select('*, courses(*)')
      .eq('user_id', user.id)
      .order('enrolled_at', { ascending: false });

    return data || [];
  },

  /** Check if the current user is enrolled in a course */
  async isEnrolled(courseId) {
    const { data: { user } } = await sb.auth.getUser();
    if (!user) return false;

    const { data } = await sb
      .from('enrollments')
      .select('id')
      .eq('user_id', user.id)
      .eq('course_id', courseId)
      .maybeSingle();

    return !!data;
  }
};
