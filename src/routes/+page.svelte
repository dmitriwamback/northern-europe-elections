
<script>
    import { onMount } from 'svelte';
    import { geoConicConformal, geoPath, geoArea, geoGraticule } from 'd3-geo';

    const width = 900;
    const height = 900;

    const COUNTRY = {
        DNK: 'Denmark',
        FIN: 'Finland',
        ISL: 'Iceland',
        NOR: 'Norway',
        SWE: 'Sweden',
        EST: 'Estonia',
        LVA: 'Latvia',
        LTU: 'Lithuania',
        RUS: 'Russia'
    };

    let features = $state.raw([]);
    let hovered = $state.raw(null);
    let selected = $state.raw(null);

    const active = $derived(hovered ?? selected);
    const countryCount = $derived(
        new Set(features.map((f) => f.properties.country)).size
    );

    function fixWinding(feature) {
        if (geoArea(feature) <= 2 * Math.PI) {
            return feature;
        }

        const geometry = feature.geometry;
        const reverseRings = (polygon) =>
            polygon.map((ring) => ring.slice().reverse());

        return {
            ...feature,
            geometry: geometry.type === 'Polygon' ? {
                    type: 'Polygon',
                    coordinates: reverseRings(geometry.coordinates)
                } : {
                    type: 'MultiPolygon',
                    coordinates: geometry.coordinates.map(reverseRings)
                }
        };
    }

    onMount(async () => {
        try {
            const response = await fetch('/boundaries.geojson');

            if (!response.ok) {
                throw new Error(`Failed to load boundaries: ${response.status}`);
            }

            const data = await response.json();
            features = data.features.map(fixWinding);
        } 
        catch (error) {
            console.error('Could not load map boundaries:', error);
        }
    });

    const projection = $derived.by(() =>
        geoConicConformal()
            .rotate([-20, 0])
            .parallels([55, 70])
            .fitSize([width, height], {
                type: 'FeatureCollection',
                features
            })
    );

    const path = $derived(geoPath(projection));

    const grid = $derived(
        path(
            geoGraticule()
                .extent([[-30, 50], [50, 75]])
                .step([5, 5])()
        )
    );

    const view = $derived.by(() => {
        if (!selected) {
            return 'translate(0px, 0px) scale(1)';
        }

        const [[x0, y0], [x1, y1]] = path.bounds(selected);

        const scale = Math.min(
            10,
            0.8 / Math.max(
                (x1 - x0) / width,
                (y1 - y0) / height
            )
        );

        const x = width / 2 - (scale * (x0 + x1)) / 2;
        const y = height / 2 - (scale * (y0 + y1)) / 2;

        return `translate(${x}px, ${y}px) scale(${scale})`;
    });

    function pick(feature) {
        selected = selected === feature ? null : feature;
    }

    function resetView() {
        selected = null;
    }

    function handleKeydown(event) {
        if (event.key === 'Escape') {
            resetView();
        }
    }
</script>

<svelte:head>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
    <link
        rel="stylesheet"
        href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500&family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=JetBrains+Mono:wght@400&display=swap"
    />
</svelte:head>

<svelte:window onkeydown={handleKeydown} />

<div class="app">
    <header class="bar">
        <div class="brand">
            <svg
                class="mark"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.8"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
            >
                <path d="M4 8h13M13 4l4 4-4 4M20 16H7M11 12l-4 4 4 4" />
            </svg>

            Electoral shift
        </div>
    </header>

    <main class="workspace">
        <aside class="sidebar">
            <section class="region-panel">
                <p class="kicker">
                    {#if active}
                        {COUNTRY[active.properties.country] ?? active.properties.country}
                        · {active.properties.level === 2 ? 'District' : 'Region'}
                    {:else}
                        Northern Europe Observatory
                    {/if}
                </p>

                <h2 class:muted={!active}>
                    {active ? active.properties.name : 'Hover a region'}
                </h2>

                <p class="hint">
                    {#if active}
                        {selected === active ? 'Selected region' : 'Currently hovered'}
                    {:else}
                        Hover over a region on the map to inspect its election information.
                    {/if}
                </p>
            </section>

            <div class="divider"></div>

            <section class="election-panel">
                <p class="section-label">Election results</p>

                {#each [
                    { label: 'Reported winner', value: '—' },
                    { label: 'Vote share', value: '—' },
                    { label: 'Election year', value: '—' }
                ] as result}
                    <div class="result">
                        <span class="result-label">{result.label}</span>
                        <span class="result-value">{result.value}</span>
                    </div>
                {/each}

                <p class="data-note">Election data not connected yet.</p>
            </section>

            <div class="divider"></div>

            <section class="stats">
                <div class="stat">
                    <dt>Regions</dt>
                    <dd>{features.length}</dd>
                </div>

                <div class="stat">
                    <dt>Countries</dt>
                    <dd>{countryCount}</dd>
                </div>
            </section>
        </aside>

        <section class="map-section">
            <div class="map-heading">
                <span>GEOGRAPHIC OVERVIEW</span>
                <span>{selected ? 'REGION SELECTED' : 'INTERACTIVE MAP'}</span>
            </div>

            <div class="frame">
                {#if features.length}
                    <svg
                        class="map"
                        viewBox="0 0 {width} {height}"
                        preserveAspectRatio="xMidYMid meet"
                        role="img"
                        aria-label="Region map"
                    >
                        <g class="cam" style:transform={view}>
                            <path class="grid" d={grid} />

                            <g class="layer">
                                {#each features as feature (feature.properties.id)}
                                    <!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_static_element_interactions -->
                                    <path
                                        d={path(feature)}
                                        class:l2={feature.properties.level === 2}
                                        class:reveal={selected === feature}
                                        onmouseenter={() => hovered = feature}
                                        onmouseleave={() => hovered = null}
                                        onclick={() => pick(feature)}
                                    />
                                {/each}

                                {#if hovered}
                                    <path class="hl" d={path(hovered)} />
                                {/if}
                            </g>
                        </g>
                    </svg>

                    <svg
                        class="compass"
                        viewBox="0 0 56 56"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="1.2"
                        aria-hidden="true"
                    >
                        <circle cx="28" cy="28" r="22" />
                        <path d="M28 10l5 18h-10z" fill="currentColor" stroke="none" />
                        <text
                            x="28"
                            y="50"
                            text-anchor="middle"
                            font-size="9"
                            fill="currentColor"
                            stroke="none"
                            font-family="JetBrains Mono, monospace"
                        >N</text>
                    </svg>
                {/if}

                {#if selected}
                    <div class="corner">
                        <button class="float back" onclick={resetView}>
                            ← All regions
                        </button>
                    </div>
                {/if}

                <p class="float tag">
                    {selected ? 'Esc to zoom out' : 'Click a region to zoom'}
                </p>
            </div>
        </section>
    </main>
</div>

<style>
    :global(body) {
        margin: 0;
        background-color: #f4f3ef;
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    .app {
        --ink: #202b3b;
        --ink-soft: #788392;
        --rule: rgba(32, 43, 59, 0.1);
        --rule-strong: rgba(32, 43, 59, 0.2);

        --paper: #f4f3ef;
        --surface: rgba(255, 255, 255, 0.91);

        --sea: #e5ebef;
        --grid: rgba(48, 65, 83, 0.09);
        --land: #cbd3da;
        --edge: #929eaa;

        --accent: #3e6fa3;
        --accent-tint: #dfe7f0;

        --radius-sm: 4px;
        --radius-md: 8px;
        --radius-lg: 12px;
        --cut: 14px;

        --display: 'Fraunces', Georgia, serif;
        --body: 'Figtree', ui-sans-serif, system-ui, sans-serif;
        --mono: 'JetBrains Mono', ui-monospace, monospace;
        --pad: clamp(0.75rem, 2.5vw, 1.75rem);

        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        width: 100%;
        min-height: 100svh;
        padding: var(--pad) var(--pad) 0;

        color: var(--ink);
        font-family: var(--body);
        line-height: 1.5;
        -webkit-font-smoothing: antialiased;
    }

    .app *,
    .app *::before,
    .app *::after {
        box-sizing: border-box;
    }

    /* Header */

    .bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 1rem;
        padding-bottom: 0.75rem;
        border-bottom: 1px solid var(--rule);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 0.55rem;

        font-family: var(--display);
        font-size: 1.3rem;
        font-weight: 500;
        letter-spacing: -0.005em;
    }

    .mark {
        width: 1.35rem;
        height: 1.35rem;
        color: var(--accent);
    }

    /* Main layout */

    .workspace {
        display: grid;
        grid-template-columns: minmax(250px, 0.34fr) minmax(0, 1fr);
        gap: 1rem;
        flex: 1;
        min-height: 0;
        margin-bottom: var(--pad);
    }

    /* Sidebar */

    .sidebar {
        display: flex;
        flex-direction: column;
        gap: 1.4rem;
        min-width: 0;
        padding: 1.25rem;

        background: var(--surface);
        backdrop-filter: blur(8px);
        border: 1px solid var(--rule-strong);
        border-radius: var(--radius-lg);
    }

    .region-panel {
        min-height: 125px;
    }

    .kicker {
        margin: 0 0 0.5rem;

        color: var(--accent);
        font-family: var(--display);
        font-size: 1.05rem;
        font-style: italic;
    }

    h2 {
        margin: 0;

        font-family: var(--display);
        font-size: clamp(1.6rem, 3vw, 2.3rem);
        font-weight: 500;
        line-height: 1.1;
        letter-spacing: -0.01em;
        overflow-wrap: anywhere;
    }

    h2.muted {
        color: var(--ink-soft);
        font-style: italic;
        font-weight: 400;
    }

    .hint {
        margin: 0.65rem 0 0;
        color: var(--ink-soft);
        font-size: 0.82rem;
    }

    .divider {
        width: 100%;
        height: 1px;
        background: var(--rule);
    }

    /* Election information */

    .section-label {
        margin: 0 0 1rem;

        color: var(--ink-soft);
        font-family: var(--mono);
        font-size: 0.68rem;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    }

    .result {
        display: flex;
        flex-direction: column;
        gap: 0.15rem;
        padding: 0.7rem 0;
        border-bottom: 1px solid var(--rule);
    }

    .result-label {
        color: var(--ink-soft);
        font-size: 0.75rem;
    }

    .result-value {
        font-size: 1rem;
        font-weight: 500;
    }

    .data-note {
        margin: 0.8rem 0 0;
        color: var(--ink-soft);
        font-size: 0.72rem;
        font-style: italic;
    }

    /* Statistics */

    .stats {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.5rem;
        margin: 0;
    }

    .stat {
        min-width: 0;
        padding: 0.65rem 0.75rem;

        background: var(--paper);
        border: 1px solid var(--rule);
        border-radius: var(--radius-md);
    }

    .stat dt {
        color: var(--ink-soft);
        font-size: 0.72rem;
    }

    .stat dd {
        margin: 0.15rem 0 0;

        font-family: var(--mono);
        font-size: 1.35rem;
        font-variant-numeric: tabular-nums;
        line-height: 1.2;
    }

    /* Map */

    .map-section {
        display: flex;
        flex-direction: column;
        min-width: 0;
    }

    .map-heading {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        padding: 0.2rem 0.2rem 0.65rem;

        color: var(--ink-soft);
        font-family: var(--mono);
        font-size: 0.65rem;
        letter-spacing: 0.04em;
    }

    .frame {
        position: relative;
        flex: 1;
        height: min(80svh, 900px);
        min-height: 520px;
        overflow: hidden;

        background: var(--sea);
        border: 1px solid var(--rule-strong);
        border-radius: var(--radius-lg) 0 var(--radius-lg) var(--radius-lg);
        clip-path: polygon(
            0 0,
            calc(100% - var(--cut)) 0,
            100% var(--cut),
            100% 100%,
            0 100%
        );
    }

    .map {
        position: absolute;
        inset: 0;
        display: block;
        width: 100%;
        height: 100%;
        user-select: none;
    }

    .cam {
        transform-origin: 0 0;
        transition: transform 0.45s cubic-bezier(0.2, 0.7, 0.2, 1);
    }

    .grid {
        fill: none;
        stroke: var(--grid);
        stroke-width: 0.8;
        vector-effect: non-scaling-stroke;
        pointer-events: none;
    }

    .layer path {
        fill: var(--land);
        stroke: var(--edge);
        stroke-width: 0.9;
        stroke-linejoin: round;
        vector-effect: non-scaling-stroke;
        cursor: pointer;
        transition: fill 0.1s;
    }

    .layer path.l2 {
        stroke-width: 0.6;
    }

    .layer path:hover:not(.reveal),
    .layer path.reveal {
        fill: var(--accent-tint);
    }

    .layer path.reveal {
        stroke: var(--accent);
    }

    .layer path.hl {
        fill: none;
        stroke: var(--accent);
        stroke-width: 1.5;
        pointer-events: none;
    }

    /* Map controls */

    .compass {
        position: absolute;
        right: 1rem;
        bottom: 1rem;
        width: 56px;
        height: 56px;

        color: var(--ink-soft);
        opacity: 0.45;
        pointer-events: none;
    }

    .float {
        position: absolute;
        left: 0.9rem;
        margin: 0;
        padding: 0.4rem 0.8rem;

        color: var(--ink);
        font-size: 0.85rem;
        font-weight: 500;

        background: rgba(255, 255, 255, 0.94);
        border: 1px solid var(--rule-strong);
        border-radius: var(--radius-sm);
    }

    .corner {
        position: absolute;
        top: 0.9rem;
        left: 0.9rem;
        z-index: 2;
    }

    .back {
        position: static;
        font: inherit;
        font-size: 0.85rem;
        cursor: pointer;
        transition: border-color 0.12s, color 0.12s;
    }

    .back:hover {
        color: var(--accent);
        border-color: var(--accent);
    }

    .back:focus-visible {
        outline: 2px solid var(--accent);
        outline-offset: 3px;
    }

    .tag {
        bottom: 0.9rem;
        color: var(--ink-soft);
        pointer-events: none;
    }

    /* Responsive layout */

    @media (max-width: 760px) {
        .workspace {
            grid-template-columns: 1fr;
        }

        .sidebar {
            gap: 1rem;
        }

        .region-panel {
            min-height: auto;
        }

        .frame {
            height: 70svh;
            min-height: 420px;
        }
    }

    @media (max-width: 560px) {
        .frame {
            --cut: 10px;
        }

        .compass {
            width: 40px;
            height: 40px;
        }

        .map-heading {
            font-size: 0.58rem;
        }
    }

    @media (prefers-reduced-motion: reduce) {
        .app * {
            transition: none !important;
        }
    }
</style>
