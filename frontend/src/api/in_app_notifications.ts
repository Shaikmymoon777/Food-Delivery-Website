import { fetchApi } from './client.ts';

export interface InAppNotification {
  id: number;
  title: string;
  content: string;
  createdAt: string;
}

export async function getInAppNotifications(): Promise<InAppNotification[]> {
  return fetchApi('/api/in_app_notifications', {
    method: 'GET',
  });
}
