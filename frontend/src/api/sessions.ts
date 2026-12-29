import { fetchApi } from './client.ts';

export interface Session {
  id: number;
  accountId: number;
  token: string;
  role: string;
  createdAt: string;
  expiresAt: string;
}

export async function createSession(data: any): Promise<Session> {
  return fetchApi('/api/sessions', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function deleteSession(id: number): Promise<void> {
  return fetchApi(`/api/sessions/${id}`, {
    method: 'DELETE',
  });
}