import React, { useState } from 'react';
import { GymClassCreate, GymClassUpdate } from '../api/gym_classes.ts';

interface GymClassFormProps {
  initialData?: Partial<GymClassCreate>;
  onSubmit: (data: GymClassCreate | GymClassUpdate) => Promise<void>;
  submitLabel: string;
}

export const GymClassForm: React.FC<GymClassFormProps> = ({ initialData, onSubmit, submitLabel }) => {
  const [name, setName] = useState(initialData?.name || '');
  const [description, setDescription] = useState(initialData?.description || '');
  const [startTime, setStartTime] = useState(initialData?.startTime ? new Date(initialData.startTime).toISOString().slice(0, 16) : '');
  const [durationMinutes, setDurationMinutes] = useState(initialData?.durationMinutes?.toString() || '');
  const [capacity, setCapacity] = useState(initialData?.capacity?.toString() || '');
  const [cancellationDeadlineHours, setCancellationDeadlineHours] = useState(initialData?.cancellationDeadlineHours?.toString() || '');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    try {
      const data = {
        name,
        description: description || null,
        startTime: new Date(startTime).toISOString(),
        durationMinutes: parseInt(durationMinutes, 10),
        capacity: parseInt(capacity, 10),
        cancellationDeadlineHours: parseFloat(cancellationDeadlineHours),
      };
      await onSubmit(data);
    } catch (err: any) {
      setError(err.message || 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4 max-w-md">
      {error && <div className="text-red-600 bg-red-50 p-2 rounded">{error}</div>}
      <div>
        <label className="block text-sm font-medium text-gray-700">Name</label>
        <input
          type="text"
          value={name}
          onChange={(e) => setName(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
          required
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Description</label>
        <textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Start Time</label>
        <input
          type="datetime-local"
          value={startTime}
          onChange={(e) => setStartTime(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
          required
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Duration (minutes)</label>
        <input
          type="number"
          value={durationMinutes}
          onChange={(e) => setDurationMinutes(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
          required
          min="1"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Capacity</label>
        <input
          type="number"
          value={capacity}
          onChange={(e) => setCapacity(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
          required
          min="1"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Cancellation Deadline (hours)</label>
        <input
          type="number"
          step="0.1"
          value={cancellationDeadlineHours}
          onChange={(e) => setCancellationDeadlineHours(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
          required
          min="0"
        />
      </div>
      <button
        type="submit"
        disabled={loading}
        className="w-full bg-blue-600 text-white p-2 rounded-md hover:bg-blue-700 disabled:opacity-50"
      >
        {loading ? 'Saving...' : submitLabel}
      </button>
    </form>
  );
};
