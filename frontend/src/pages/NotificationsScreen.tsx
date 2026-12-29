import React from 'react';
import { NotificationList } from '../components/NotificationList.tsx';

export const NotificationsScreen: React.FC = () => {
  return (
    <div className="max-w-3xl mx-auto p-4">
      <h1 className="text-2xl font-bold mb-6">Notifications</h1>
      <NotificationList />
    </div>
  );
};
