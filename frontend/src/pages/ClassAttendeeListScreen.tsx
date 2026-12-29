import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { getClassAttendees, GymClassAttendeesOut } from '../api/gym_classes.ts';

export const ClassAttendeeListScreen: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [data, setData] = useState<GymClassAttendeesOut | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!id) return;
    getClassAttendees(parseInt(id, 10))
      .then(setData)
      .catch((err: any) => setError(err.message || 'Failed to load attendees'))
      .finally(() => setLoading(false));
  }, [id]);

  if (loading) {
    return <div className="p-4">Loading attendees...</div>;
  }

  if (error) {
    return (
      <div className="p-4">
        <div className="text-red-600 bg-red-50 p-4 rounded mb-4">{error}</div>
        <Link to="/classes" className="text-blue-600 hover:underline">Back to Classes</Link>
      </div>
    );
  }

  if (!data) {
    return <div className="p-4">No data found.</div>;
  }

  return (
    <div className="max-w-4xl mx-auto p-4">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Class Attendees</h1>
        <Link to={`/classes/${id}`} className="text-blue-600 hover:underline">Back to Class</Link>
      </div>

      <div className="bg-white shadow rounded-lg p-6 mb-6">
        <h2 className="text-lg font-semibold mb-2">Capacity Overview</h2>
        <p className="text-gray-700">
          Remaining Capacity: <span className="font-bold">{data.remainingCapacity}</span>
        </p>
        <p className="text-gray-700">
          Total Attendees: <span className="font-bold">{data.attendees.length}</span>
        </p>
      </div>

      <div className="bg-white shadow rounded-lg overflow-hidden">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Member Name</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Booked At</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {data.attendees.length === 0 ? (
              <tr>
                <td colSpan={2} className="px-6 py-4 text-center text-gray-500">
                  No attendees yet.
                </td>
              </tr>
            ) : (
              data.attendees.map((attendee) => (
                <tr key={attendee.bookingId}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {attendee.memberName}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {new Date(attendee.bookedAt).toLocaleString()}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};
