import { fetchApi } from './client.ts';

export interface JobRunResponse {
  job: string;
  processed: number;
  sent: number;
  failed: number;
}

export async function runSendUpcomingClassRemindersJob(now?: string): Promise<JobRunResponse> {
  return fetchApi('/api/jobs/send_upcoming_class_reminders/run', {
    method: 'POST',
    body: JSON.stringify({ now }),
  });
}
