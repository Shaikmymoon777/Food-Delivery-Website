import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getGymClass, GymClass } from '../api/gym_classes.ts';
import { createBooking } from '../api/bookings.ts';

export const ClassBookingScreen: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [gymClass, setGymClass] = useState<GymClass | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [bookingError, setBookingError] = useState('');
  const [bookingLoading, setBookingLoading] = useState(false);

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

  const handleBook = async () => {
    try {
      setBookingError('');
      setBookingLoading(true);
      if (!gymClass) return;
      await createBooking({ gymClassId: gymClass.id });
      navigate('/my-bookings');
    } catch (err: any) {
      setBookingError(err.message || 'Failed to book class');
    } finally {
      setBookingLoading(false);
    }
  };

  if (loading) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;
  if (!gymClass) return <div className="p-4">Class not found</div>;

  return (
    <div className="max-w-2xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">Book Class: {gymClass.name}</h1>
      
      {bookingError && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded">{bookingError}</div>}

      <div className="bg-white shadow rounded-lg p-6 space-y-4">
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
        
        <div className="pt-4">
          <button
            onClick={handleBook}
            disabled={bookingLoading || gymClass.status !== 'Scheduled'}
            className="w-full bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 disabled:opacity-50"
          >
            {bookingLoading ? 'Booking...' : 'Confirm Booking'}
          </button>
        </div>
      </div>
    </div>
  );
};
