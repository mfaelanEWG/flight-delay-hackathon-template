import type { Actions, PageServerLoad } from './$types';
import type { Airport } from '$lib/types';

export const load: PageServerLoad = async ({ fetch }) => {
  const res = await fetch('http://localhost:5000/airports');
  const airports: Airport[] = await res.json();
  return { airports };
};

export const actions: Actions = {
  getDelay: async ({ request, fetch }) => {
    const data = await request.formData();
    const day_of_week = Number(data.get('day'));
    const airport_id = Number(data.get('airport'));
    const fields = {
      day: data.get('day')?.toString() || '',
      airport: data.get('airport')?.toString() || ''
    };

    const res = await fetch('http://localhost:5000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ day_of_week, airport_id })
    });
    const result = await res.json();
    return { result, fields };
  }
};
