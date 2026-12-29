import { fetchApi } from './client.ts';

export interface Booking {
  id: number;
  gymClassId: number;
  memberId: number;
  status: string;
  bookedAt: string;
  cancelledAt?: string | null;
}

export interface BookingListOut {
  id: number;
  gymClassId: number;
  gymClassName: string;
  startTime: string;
  cancellationDeadlineHours: number;
  memberId: number;
  status: string;
  bookedAt: string;
  cancelledAt?: string | null;
}

export async function createBooking(data: { gymClassId: number }): Promise<Booking> {
  return fetchApi('/api/bookings', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export async function getBookings(memberId?: number | null): Promise<BookingListOut[]> {
  const params = new URLSearchParams();
  if (memberId != null) {
    params.append('memberId', memberId.toString());
  }
  const qs = params.toString();
  const url = qs ? `/api/bookings?${qs}` : '/api/bookings';
  return fetchApi(url, {
    method: 'GET',
  });
}

export async function cancelBooking(id: number): Promise<Booking> {
  return fetchApi(`/api/bookings/${id}/cancel`, {
    method: 'POST',
  });
}
