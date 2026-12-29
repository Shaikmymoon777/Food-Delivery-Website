import { fetchApi } from './client.ts';

export interface GymClass {
  id: number;
  name: string;
  description?: string | null;
  trainerId: number;
  trainerName?: string;
  startTime: string;
  durationMinutes: number;
  capacity: number;
  cancellationDeadlineHours: number;
  status: string;
}

export interface GymClassCreate {
  name: string;
  description?: string | null;
  startTime: string;
  durationMinutes: number;
  capacity: number;
  cancellationDeadlineHours: number;
}

export interface GymClassUpdate {
  name?: string | null;
  description?: string | null;
  startTime?: string | null;
  durationMinutes?: number | null;
  capacity?: number | null;
  cancellationDeadlineHours?: number | null;
}

export async function createGymClass(data: GymClassCreate): Promise<GymClass> {
  return fetchApi('/api/gym_classes', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function getGymClasses(startDate?: string, endDate?: string): Promise<GymClass[]> {
  const params = new URLSearchParams();
  if (startDate) params.append('startDate', startDate);
  if (endDate) params.append('endDate', endDate);
  const qs = params.toString();
  const url = qs ? `/api/gym_classes?${qs}` : '/api/gym_classes';
  return fetchApi(url, {
    method: 'GET',
  });
}

export async function getGymClass(id: number): Promise<GymClass> {
  return fetchApi(`/api/gym_classes/${id}`, {
    method: 'GET',
  });
}

export async function updateGymClass(id: number, data: GymClassUpdate): Promise<GymClass> {
  return fetchApi(`/api/gym_classes/${id}`, {
    method: 'PATCH',
    body: JSON.stringify(data),
  });
}

export async function cancelGymClass(id: number): Promise<{ id: number; status: string; message: string }> {
  return fetchApi(`/api/gym_classes/${id}/cancel`, {
    method: 'POST',
  });
}

export async function completeGymClass(id: number): Promise<{ id: number; status: string; message: string }> {
  return fetchApi(`/api/gym_classes/${id}/complete`, {
    method: 'POST',
  });
}

export interface Attendee {
  bookingId: number;
  memberId: number;
  memberName: string;
  bookedAt: string;
}

export interface GymClassAttendeesOut {
  gymClassId: number;
  remainingCapacity: number;
  attendees: Attendee[];
}

export async function getClassAttendees(id: number): Promise<GymClassAttendeesOut> {
  return fetchApi(`/api/gym_classes/${id}/attendees`, {
    method: 'GET',
  });
}
