import React, { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { getUserProfile, UserProfileWithRole } from '../api/user_profiles.ts';
import { deleteSession } from '../api/sessions.ts';
import { deactivateAccount } from '../api/accounts.ts';

export const ProfileScreen: React.FC = () => {
  const [profile, setProfile] = useState<UserProfileWithRole | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(true);
  const [deactivating, setDeactivating] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const profileId = localStorage.getItem('profileId') || localStorage.getItem('accountId');
        if (!profileId) {
          throw new Error('No profile ID found. Please sign in again.');
        }
        const data = await getUserProfile(parseInt(profileId, 10));
        setProfile(data);
        localStorage.setItem('profileId', data.id.toString());
      } catch (err: any) {
        setError(err.message || 'Failed to load profile');
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, []);

  const handleSignOut = async () => {
    try {
      const sessionId = localStorage.getItem('sessionId');
      if (sessionId) {
        await deleteSession(parseInt(sessionId, 10));
      }
    } catch (err) {
      console.error('Sign out error', err);
    } finally {
      localStorage.removeItem('token');
      localStorage.removeItem('accountId');
      localStorage.removeItem('sessionId');
      localStorage.removeItem('profileId');
      navigate('/sign-in');
    }
  };

  const handleDeactivate = async () => {
    if (!profile) return;
    if (!window.confirm('Are you sure you want to deactivate your account?')) return;
    
    setDeactivating(true);
    setError('');
    try {
      await deactivateAccount(profile.accountId);
      await handleSignOut();
    } catch (err: any) {
      setError(err.message || 'Failed to deactivate account');
      setDeactivating(false);
    }
  };

  if (loading) return <div className="p-4">Loading profile...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;
  if (!profile) return <div className="p-4">Profile not found.</div>;

  return (
    <div className="max-w-2xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">My Profile</h1>
      <div className="bg-white shadow rounded-lg p-6 space-y-4">
        <div>
          <h3 className="text-sm font-medium text-gray-500">Full Name</h3>
          <p className="mt-1 text-lg text-gray-900">{profile.fullName}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Email</h3>
          <p className="mt-1 text-lg text-gray-900">{profile.email}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Phone Number</h3>
          <p className="mt-1 text-lg text-gray-900">{profile.phoneNumber || 'Not provided'}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Role</h3>
          <p className="mt-1 text-lg text-gray-900 capitalize">{profile.role}</p>
        </div>
        
        <div className="pt-4 flex gap-4 border-t">
          <Link
            to="/profile/edit"
            className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
          >
            Edit Profile
          </Link>
          <button
            onClick={handleSignOut}
            className="bg-gray-200 text-gray-800 px-4 py-2 rounded hover:bg-gray-300"
          >
            Sign Out
          </button>
          <button
            onClick={handleDeactivate}
            disabled={deactivating}
            className="bg-red-600 text-white px-4 py-2 rounded hover:bg-red-700 disabled:opacity-50 ml-auto"
          >
            {deactivating ? 'Deactivating...' : 'Deactivate Account'}
          </button>
        </div>
      </div>
    </div>
  );
};
