import { fetchApi } from './client.ts';

export interface UserProfile {
  id: number;
  accountId: number;
  fullName: string;
  phoneNumber?: string | null;
}

export interface UserProfileWithRole extends UserProfile {
  email: string;
  role: string;
}

export async function createUserProfile(data: { fullName: string; phoneNumber?: string | null }): Promise<UserProfile> {
  return fetchApi('/api/user_profiles', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function getUserProfile(id: number): Promise<UserProfileWithRole> {
  return fetchApi(`/api/user_profiles/${id}`, {
    method: 'GET',
  });
}

export async function updateUserProfile(id: number, data: { fullName?: string | null; phoneNumber?: string | null }): Promise<UserProfileWithRole> {
  return fetchApi(`/api/user_profiles/${id}`, {
    method: 'PATCH',
    body: JSON.stringify(data),
  });
}
