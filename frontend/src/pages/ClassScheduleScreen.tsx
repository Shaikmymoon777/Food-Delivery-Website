import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getGymClasses, GymClass } from '../api/gym_classes.ts';

export const ClassScheduleScreen: React.FC = () => {
  const [classes, setClasses] = useState<GymClass[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [startDate, setStartDate] = useState('');
  const [endDate, setEndDate] = useState('');

  const fetchClasses = async () => {
    setLoading(true);
    setError('');
    try {
      const start = startDate ? new Date(startDate).toISOString() : undefined;
      const end = endDate ? new Date(endDate).toISOString() : undefined;
      const data = await getGymClasses(start, end);
      setClasses(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load classes');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchClasses();
  }, [startDate, endDate]);

  return (
    <div className="max-w-4xl mx-auto p-4">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Class Schedule</h1>
        <Link to="/classes/create" className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
          Create Class
        </Link>
      </div>

      <div className="mb-6 flex gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700">Start Date</label>
          <input
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
            className="mt-1 block rounded-md border-gray-300 shadow-sm p-2 border"
          />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">End Date</label>
          <input
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
            className="mt-1 block rounded-md border-gray-300 shadow-sm p-2 border"
          />
        </div>
      </div>

      {error && <div className="text-red-600 bg-red-50 p-4 rounded mb-4">{error}</div>}
      
      {loading ? (
        <div>Loading...</div>
      ) : classes.length === 0 ? (
        <div className="text-gray-500">No classes found.</div>
      ) : (
        <div className="grid gap-4">
          {classes.map((c) => (
            <Link key={c.id} to={`/classes/${c.id}`} className="block bg-white shadow rounded-lg p-4 hover:shadow-md transition-shadow">
              <div className="flex justify-between items-start">
                <div>
                  <h2 className="text-xl font-semibold text-blue-600">{c.name}</h2>
                  <p className="text-gray-600">{new Date(c.startTime).toLocaleString()}</p>
                  <p className="text-sm text-gray-500">Trainer: {c.trainerName}</p>
                </div>
                <div className="text-right">
                  <span className={`inline-block px-2 py-1 text-sm rounded ${
                    c.status === 'Scheduled' ? 'bg-green-100 text-green-800' :
                    c.status === 'Cancelled' ? 'bg-red-100 text-red-800' :
                    'bg-gray-100 text-gray-800'
                  }`}>
                    {c.status}
                  </span>
                  <p className="text-sm text-gray-500 mt-1">{c.durationMinutes} min</p>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};
