import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { createSession } from '../api/sessions.ts';
import { reactivateAccount } from '../api/accounts.ts';

export const SignInScreen: React.FC = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [isDeactivated, setIsDeactivated] = useState(false);
  const [reactivating, setReactivating] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setIsDeactivated(false);
    setLoading(true);

    try {
      const session = await createSession({ email, password });
      localStorage.setItem('token', session.token);
      localStorage.setItem('accountId', session.accountId.toString());
      localStorage.setItem('sessionId', session.id.toString());
      navigate('/profile');
    } catch (err: any) {
      if (err.message === 'account.status == Deactivated') {
        setIsDeactivated(true);
        setError('Your account is deactivated. Would you like to reactivate it?');
      } else {
        setError(err.message || 'Failed to sign in');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleReactivate = async () => {
    setReactivating(true);
    setError('');
    try {
      await reactivateAccount({ email, password });
      // After successful reactivation, try signing in again
      const session = await createSession({ email, password });
      localStorage.setItem('token', session.token);
      localStorage.setItem('accountId', session.accountId.toString());
      localStorage.setItem('sessionId', session.id.toString());
      navigate('/profile');
    } catch (err: any) {
      setError(err.message || 'Failed to reactivate account');
    } finally {
      setReactivating(false);
    }
  };

  return (
    <div className="max-w-md mx-auto mt-8">
      <h1 className="text-2xl font-bold mb-6 text-center">Sign In</h1>
      <form onSubmit={handleSubmit} className="space-y-4 bg-white p-6 rounded shadow">
        {error && <div className="text-red-600 text-sm">{error}</div>}
        <div>
          <label className="block text-sm font-medium text-gray-700">Email</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
            className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Password</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm p-2"
          />
        </div>
        {!isDeactivated ? (
          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 disabled:opacity-50"
          >
            {loading ? 'Signing in...' : 'Sign In'}
          </button>
        ) : (
          <div className="flex gap-4">
            <button
              type="button"
              onClick={handleReactivate}
              disabled={reactivating}
              className="w-full bg-green-600 text-white py-2 px-4 rounded hover:bg-green-700 disabled:opacity-50"
            >
              {reactivating ? 'Reactivating...' : 'Reactivate Account'}
            </button>
            <button
              type="button"
              onClick={() => setIsDeactivated(false)}
              className="w-full bg-gray-200 text-gray-800 py-2 px-4 rounded hover:bg-gray-300"
            >
              Cancel
            </button>
          </div>
        )}
      </form>
    </div>
  );
};

