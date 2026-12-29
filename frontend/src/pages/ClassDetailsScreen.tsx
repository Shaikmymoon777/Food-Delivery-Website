import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { getGymClass, GymClass, cancelGymClass, completeGymClass } from '../api/gym_classes.ts';

export const ClassDetailsScreen: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [gymClass, setGymClass] = useState<GymClass | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [actionError, setActionError] = useState('');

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

  const handleCancel = async () => {
    try {
      setActionError('');
      if (!gymClass) return;
      const res = await cancelGymClass(gymClass.id);
      setGymClass({ ...gymClass, status: res.status });
    } catch (err: any) {
      setActionError(err.message || 'Failed to cancel class');
    }
  };

  const handleComplete = async () => {
    try {
      setActionError('');
      if (!gymClass) return;
      const res = await completeGymClass(gymClass.id);
      setGymClass({ ...gymClass, status: res.status });
    } catch (err: any) {
      setActionError(err.message || 'Failed to complete class');
    }
  };

  if (loading) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;
  if (!gymClass) return <div className="p-4">Class not found</div>;

  return (
    <div className="max-w-2xl mx-auto p-4">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">{gymClass.name}</h1>
        {gymClass.status === 'Scheduled' && (
          <div className="flex gap-2">
            <Link to={`/classes/${gymClass.id}/book`} className="bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">
              Book Spot
            </Link>
            <Link to={`/classes/${gymClass.id}/edit`} className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
              Edit Class
            </Link>
            <Link to={`/classes/${gymClass.id}/attendees`} className="bg-indigo-600 text-white px-4 py-2 rounded hover:bg-indigo-700">
              View Attendees
            </Link>
            <button onClick={handleComplete} className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">
              Complete Class
            </button>
            <button onClick={handleCancel} className="bg-red-600 text-white px-4 py-2 rounded hover:bg-red-700">
              Cancel Class
            </button>
          </div>
        )}
      </div>
      
      {actionError && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded">{actionError}</div>}

      <div className="bg-white shadow rounded-lg p-6 space-y-4">
        <div>
          <h3 className="text-sm font-medium text-gray-500">Status</h3>
          <p className="mt-1 text-lg">{gymClass.status}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Description</h3>
          <p className="mt-1">{gymClass.description || 'No description provided.'}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Trainer</h3>
          <p className="mt-1">{gymClass.trainerName}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Start Time</h3>
          <p className="mt-1">{new Date(gymClass.startTime).toLocaleString()}</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Duration</h3>
          <p className="mt-1">{gymClass.durationMinutes} minutes</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Capacity</h3>
          <p className="mt-1">{gymClass.capacity} attendees</p>
        </div>
        <div>
          <h3 className="text-sm font-medium text-gray-500">Cancellation Deadline</h3>
          <p className="mt-1">{gymClass.cancellationDeadlineHours} hours before start</p>
        </div>
      </div>
    </div>
  );
};
