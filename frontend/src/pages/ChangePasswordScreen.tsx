import React from 'react';
import { ChangePasswordForm } from '../components/ChangePasswordForm.tsx';

export const ChangePasswordScreen: React.FC = () => {
  // In a real app, accountId would come from auth context
  const accountId = Number(localStorage.getItem('accountId')) || 1;

  return (
    <div className="max-w-md mx-auto mt-10 p-6 bg-white rounded shadow">
      <h1 className="text-2xl font-bold mb-6">Change Password</h1>
      <ChangePasswordForm accountId={accountId} />
    </div>
  );
};