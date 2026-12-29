import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getGymClass, updateGymClass, GymClass, GymClassUpdate } from '../api/gym_classes.ts';
import { GymClassForm } from '../components/GymClassForm.tsx';

export const EditClassScreen: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [gymClass, setGymClass] = useState<GymClass | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchClass = async () => {
      try {
        if (!id) return;
        const data = await getGymClass(parseInt(id, 10));
        setGymClass(data);
      } catch (err: any) {
        setError(err.message || 'Failed to load class details');
      } finally {
        setLoading(false);
      }
    };
    fetchClass();
  }, [id]);

  const handleSubmit = async (data: any) => {
    if (!id) return;
    await updateGymClass(parseInt(id, 10), data as GymClassUpdate);
    navigate(`/classes/${id}`);
  };

  if (loading) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;
  if (!gymClass) return <div className="p-4">Class not found</div>;

  return (
    <div className="max-w-2xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">Edit Gym Class</h1>
      <div className="bg-white shadow rounded-lg p-6">
        <GymClassForm initialData={gymClass} onSubmit={handleSubmit} submitLabel="Save Changes" />
      </div>
    </div>
  );
};
