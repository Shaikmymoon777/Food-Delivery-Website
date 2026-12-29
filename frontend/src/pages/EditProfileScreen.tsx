import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { getUserProfile, updateUserProfile, createUserProfile, UserProfileWithRole } from '../api/user_profiles.ts';
import { ProfileForm } from '../components/ProfileForm.tsx';

export const EditProfileScreen: React.FC = () => {
  const [profile, setProfile] = useState<UserProfileWithRole | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const profileId = localStorage.getItem('profileId') || localStorage.getItem('accountId');
        if (!profileId) {
          throw new Error('Not signed in');
        }
        const data = await getUserProfile(parseInt(profileId, 10));
        setProfile(data);
        localStorage.setItem('profileId', data.id.toString());
      } catch (err: any) {
        if (err.message.includes('404')) {
          // Profile doesn't exist yet, we can create it
          setProfile(null);
        } else {
          setError(err.message || 'Failed to load profile');
        }
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, []);

  const handleSubmit = async (data: { fullName: string; phoneNumber: string | null }) => {
    try {
      if (profile) {
        await updateUserProfile(profile.id, data);
      } else {
        const newProfile = await createUserProfile(data);
        localStorage.setItem('profileId', newProfile.id.toString());
      }
      navigate('/profile');
    } catch (err: any) {
      throw err;
    }
  };

  if (loading) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;

  return (
    <div className="max-w-2xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">{profile ? 'Edit Profile' : 'Create Profile'}</h1>
      <div className="bg-white shadow rounded-lg p-6">
        <ProfileForm
          initialData={profile ? { fullName: profile.fullName, phoneNumber: profile.phoneNumber || null } : undefined}
          onSubmit={handleSubmit}
          submitLabel={profile ? 'Save Changes' : 'Create Profile'}
        />
      </div>
    </div>
  );
};
