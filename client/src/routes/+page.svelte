<script lang="ts">
  import type { Airport } from '$lib/types';
  export let data: { airports: Airport[] };
  export let form: any;

  let selectedAirport = form?.fields?.airport || '';
  let selectedDay = form?.fields?.day || '';

  const days = [
    { name: 'Monday', value: 1 },
    { name: 'Tuesday', value: 2 },
    { name: 'Wednesday', value: 3 },
    { name: 'Thursday', value: 4 },
    { name: 'Friday', value: 5 },
    { name: 'Saturday', value: 6 },
    { name: 'Sunday', value: 7 }
  ];

  // Helper to get airport name from id
  function getAirportName(id: string) {
    const found = data.airports.find(a => a.AirportID.toString() === id);
    return found ? found.AirportName : '';
  }
  // Helper to get day name from value
  function getDayName(val: string) {
    const found = days.find(d => d.value.toString() === val);
    return found ? found.name : '';
  }

  // Use form.fields for display after submit
  $: displayAirport = form && form.fields ? form.fields.airport : selectedAirport;
  $: displayDay = form && form.fields ? form.fields.day : selectedDay;
</script>

<h1>Flight Delay Prediction</h1>

<form method="POST" action="?/getDelay" class="form-vertical ryanair-theme">
  <label>
    Airport:
    <select name="airport" bind:value={selectedAirport} required>
      <option value="" disabled>Select airport</option>
      {#each data.airports as airport (airport.AirportID)}
        <option value={airport.AirportID}>{airport.AirportName}</option>
      {/each}
    </select>
  </label>
  <label>
    Day of Week:
    <select name="day" bind:value={selectedDay} required>
      <option value="" disabled>Select day</option>
      {#each days as day (day.value)}
        <option value={day.value}>{day.name}</option>
      {/each}
    </select>
  </label>
  <button type="submit">Predict Delay</button>
</form>

<div class="result">
  {#if form && form.result && displayAirport && displayDay}
    <div class="selected-info">{getAirportName(displayAirport)} - {getDayName(displayDay)}</div>
  {/if}
  <p>Probability of delay: {form && form.result ? Math.round(form.result.probability_delayed * 100) + '%' : '-'}</p>
  <p>Confidence: {form && form.result ? form.result.confidence_percent + '%' : '-'}</p>
  {#if form && form.error}
    <p style="color: red">{form.error}</p>
  {/if}
</div>

<style>
:root {
  --ryanair-blue: #073590;
  --ryanair-yellow: #ffd600;
  --ryanair-white: #fff;
}

body {
  background: var(--ryanair-blue);
  color: var(--ryanair-white);
}

h1 {
  color: var(--ryanair-yellow);
  text-align: center;
  margin-bottom: 2rem;
}

.ryanair-theme {
  background: var(--ryanair-blue);
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(7,53,144,0.08);
  padding: 2rem 1.5rem;
  max-width: 350px;
  margin: 2rem auto;
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
  border: 2px solid var(--ryanair-yellow);
}

label {
  display: flex;
  flex-direction: column;
  font-weight: 500;
  gap: 0.4rem;
  color: var(--ryanair-white);
}

select {
  padding: 0.5rem;
  font-size: 1rem;
  border-radius: 6px;
  border: 1px solid var(--ryanair-yellow);
  background: var(--ryanair-white);
  color: var(--ryanair-blue);
  margin-top: 0.2rem;
}
select:focus {
  outline: 2px solid var(--ryanair-yellow);
  outline-offset: 2px;
}

button {
  background: var(--ryanair-yellow);
  color: var(--ryanair-blue);
  border: none;
  border-radius: 6px;
  padding: 0.7rem 1.2rem;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  margin-top: 1rem;
  transition: background 0.2s;
}
button:hover, button:focus {
  background: #ffe066;
  color: var(--ryanair-blue);
  outline: 2px solid var(--ryanair-blue);
  outline-offset: 2px;
}

.result {
  margin: 2rem auto 0 auto;
  background: var(--ryanair-white);
  color: var(--ryanair-blue);
  padding: 1rem;
  border-radius: 8px;
  box-shadow: 0 1px 4px rgba(7,53,144,0.08);
  max-width: 350px;
  text-align: center;
  border: 2px solid var(--ryanair-yellow);
}
.result p {
  color: var(--ryanair-blue);
  font-weight: 600;
}
.selected-info {
  font-weight: bold;
  margin-bottom: 0.5rem;
  color: var(--ryanair-blue);
  background: var(--ryanair-yellow);
  border-radius: 6px;
  padding: 0.3rem 0.7rem;
  display: inline-block;
}
</style>
