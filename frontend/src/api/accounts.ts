import { fetchApi } from './client.ts';

export interface Account {
  id: number;
  email: string;
  role: string;
  status: string;
  createdAt: string;
}

export async function registerAccount(data: any): Promise<Account> {
  return fetchApi('/api/accounts/register', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function provisionTrainer(data: any): Promise<Account> {
  return fetchApi('/api/accounts/trainer', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function updateAccount(id: number, data: any): Promise<Account> {
  return fetchApi(`/api/accounts/${id}`, {
    method: 'PATCH',
    body: JSON.stringify(data),
  });
}

export async function requestPasswordReset(data: { email: string }): Promise<{ message: string }> {
  return fetchApi('/api/accounts/password-reset', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function changePassword(id: number, data: any): Promise<{ id: number; message: string }> {
  return fetchApi(`/api/accounts/${id}/change-password`, {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function deactivateAccount(id: number): Promise<{ id: number; status: string; message: string }> {
  return fetchApi(`/api/accounts/${id}/deactivate`, {
    method: 'POST',
  });
}

export async function reactivateAccount(data: any): Promise<{ id: number; status: string; message: string }> {
  return fetchApi('/api/accounts/reactivate', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}
