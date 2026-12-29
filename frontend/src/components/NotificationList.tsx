import React, { useEffect, useState } from 'react';
import { getInAppNotifications, InAppNotification } from '../api/in_app_notifications.ts';

export const NotificationList: React.FC = () => {
  const [notifications, setNotifications] = useState<InAppNotification[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchNotifications = async () => {
      try {
        const data = await getInAppNotifications();
        setNotifications(data);
      } catch (err: any) {
        setError(err.message || 'Failed to load notifications');
      } finally {
        setLoading(false);
      }
    };

    fetchNotifications();
  }, []);

  if (loading) {
    return <div className="p-4 text-gray-600">Loading notifications...</div>;
  }

  if (error) {
    return <div className="p-4 text-red-600 bg-red-50 rounded">{error}</div>;
  }

  if (notifications.length === 0) {
    return <div className="p-4 text-gray-600">No notifications found.</div>;
  }

  return (
    <div className="space-y-4">
      {notifications.map((notification) => (
        <div key={notification.id} className="bg-white p-4 rounded-lg shadow border border-gray-200">
          <h3 className="font-bold text-lg">{notification.title}</h3>
          <p className="text-gray-700 mt-1">{notification.content}</p>
          <p className="text-sm text-gray-500 mt-2">
            {new Date(notification.createdAt).toLocaleString()}
          </p>
        </div>
      ))}
    </div>
  );
};
