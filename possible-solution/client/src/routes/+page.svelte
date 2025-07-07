<script lang="ts">
    import type { Airport } from "$lib";
    export let data;
    export let form;

    // Use the correct keys from the API response
    const airports: Airport[] = data.airports.map((a: any) => ({ id: a.AirportID, name: a.AirportName }));

    // Days of the week, Monday=1 ... Sunday=7
    const days = [
        { name: 'Monday', value: 1 },
        { name: 'Tuesday', value: 2 },
        { name: 'Wednesday', value: 3 },
        { name: 'Thursday', value: 4 },
        { name: 'Friday', value: 5 },
        { name: 'Saturday', value: 6 },
        { name: 'Sunday', value: 7 }
    ];

    if(form && form.result) {
        console.log(form.result);
    }
</script>

<h1>Flight Delay Prediction</h1>

<form method="POST" action="?/getDelay">
    <select name="airport" required>
        <option value="" disabled selected>Select airport</option>
        {#each airports as airport (airport.id)}
            <option value={airport.id}>{airport.name}</option>
        {/each}
    </select>

    <select name="day" required>
        <option value="" disabled selected>Select day</option>
        {#each days as day (day.value)}
            <option value={day.value}>{day.name}</option>
        {/each}
    </select>
    <br>
    <button type="submit">Find delay</button>
</form>

<br />

{#if form && form.result}
    <div>
        There is a {Math.round(form.result.probability_delayed * 100)}% chance of a delay.<br>
        Confidence: {form.result.confidence_percent}%
    </div>
{/if}