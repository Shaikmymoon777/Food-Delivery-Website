import React from 'react';
import { useNavigate } from 'react-router-dom';
import { createGymClass, GymClassCreate } from '../api/gym_classes.ts';
import { GymClassForm } from '../components/GymClassForm.tsx';

export const CreateClassScreen: React.FC = () => {
  const navigate = useNavigate();

  const handleSubmit = async (data: any) => {
    await createGymClass(data as GymClassCreate);
    navigate('/classes');
  };

  return (
    <div className="max-w-2xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">Create Gym Class</h1>
      <div className="bg-white shadow rounded-lg p-6">
        <GymClassForm onSubmit={handleSubmit} submitLabel="Create Class" />
      </div>
    </div>
  );
};
