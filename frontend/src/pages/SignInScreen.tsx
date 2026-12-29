import React from 'react';
import { SignInForm } from '../components/SignInForm.tsx';

export const SignInScreen: React.FC = () => {
  return (
    <div className="max-w-md mx-auto mt-8">
      <h1 className="text-2xl font-bold mb-6 text-center">Sign In</h1>
      <SignInForm />
    </div>
  );
};
