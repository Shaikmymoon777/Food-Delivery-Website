import React, { useEffect, useState } from 'react';
import { getBookings, cancelBooking, BookingListOut } from '../api/bookings.ts';

export const MyBookingsScreen: React.FC = () => {
  const [bookings, setBookings] = useState<BookingListOut[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [actionError, setActionError] = useState('');

  const fetchBookings = async () => {
    try {
      setLoading(true);
      const data = await getBookings();
      setBookings(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load bookings');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchBookings();
  }, []);

  const handleCancel = async (id: number) => {
    try {
      setActionError('');
      await cancelBooking(id);
      await fetchBookings();
    } catch (err: any) {
      setActionError(err.message || 'Failed to cancel booking');
    }
  };

  if (loading && bookings.length === 0) return <div className="p-4">Loading...</div>;
  if (error) return <div className="p-4 text-red-600">{error}</div>;

  return (
    <div className="max-w-4xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">My Bookings</h1>
      
      {actionError && <div className="mb-4 p-3 bg-red-100 text-red-700 rounded">{actionError}</div>}

      {bookings.length === 0 ? (
        <div className="bg-white shadow rounded-lg p-6 text-center text-gray-500">
          You have no bookings yet.
        </div>
      ) : (
        <div className="space-y-4">
          {bookings.map((booking) => (
            <div key={booking.id} className="bg-white shadow rounded-lg p-6 flex justify-between items-center">
              <div>
                <h2 className="text-xl font-semibold">{booking.gymClassName}</h2>
                <p className="text-gray-600">
                  {new Date(booking.startTime).toLocaleString()}
                </p>
                <p className="text-sm text-gray-500 mt-1">
                  Status: <span className="font-medium">{booking.status}</span>
                </p>
                <p className="text-sm text-gray-500">
                  Booked at: {new Date(booking.bookedAt).toLocaleString()}
                </p>
                {booking.cancelledAt && (
                  <p className="text-sm text-gray-500">
                    Cancelled at: {new Date(booking.cancelledAt).toLocaleString()}
                  </p>
                )}
              </div>
              <div>
                {booking.status === 'Confirmed' && (
                  <button
                    onClick={() => handleCancel(booking.id)}
                    className="bg-red-600 text-white px-4 py-2 rounded hover:bg-red-700"
                  >
                    Cancel Booking
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
