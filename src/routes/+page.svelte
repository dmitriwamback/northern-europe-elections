
<script>
    import { onMount } from 'svelte';
    import { geoConicConformal, geoPath, geoArea, geoGraticule } from 'd3-geo';

    const ELECTION_CSV = '/ru_presidential_election/2024/SAGE_Russia_2024.csv';

    const SAGE_FIELDS = {
        year: 'year',
        electionType: 'election_type',
        admin1: 'NAME1',
        admin2: 'NAME2',
        candidate: 'party',
        votes: 'votes'
    };

const SAGE_DISTRICT_TO_GEO_ID = {
    "Калининград, Ленинградская": "RUS:relation-331414",
    "Калининград, Московская": "RUS:relation-331414",
    "Калининград, Центральная": "RUS:relation-331414",
    "Краснознаменская": "RUS:relation-1179566",
    "Нестеровская": "RUS:relation-1179573",
    "Озерская": "RUS:relation-1179580",
    "Неманская": "RUS:relation-1179589",
    "Советская": "RUS:relation-1179598",
    "Черняховская": "RUS:relation-1179608",
    "Правдинская": "RUS:relation-1179611",
    "Славская": "RUS:relation-1179626",
    "Полесская": "RUS:relation-1179633",
    "Гвардейская": "RUS:relation-1179641",
    "Гурьевская": "RUS:relation-1179697",
    "Багратионовская": "RUS:relation-1179704",
    "Мамоновская": "RUS:relation-1179705",
    "Балтийская": "RUS:relation-1179711",
    "Зеленоградская": "RUS:relation-1179722",
    "Светлогорский городской округ": "RUS:relation-1179723",
    "Ладушкинская": "RUS:relation-1179724",
    "Пионерская": "RUS:relation-1179725",
    "Светловская": "RUS:relation-1179727",
    "Янтарнинская": "RUS:relation-1179728",
    "Гусевская": "RUS:relation-1736274",
    "Kondopozhsky District": "RUS:relation-1020356",
    "Prionezhskiy District": "RUS:relation-1020357",
    "Petrozavodsk Urban Okrug": "RUS:relation-1020358",
    "Кемский муниципальный округ": "RUS:relation-1020359",
    "Беломорская": "RUS:relation-1020360",
    "Pitkäranta District": "RUS:relation-1020361",
    "Olonetsky District": "RUS:relation-1020362",
    "Лахденпохский муниципальный округ": "RUS:relation-1020363",
    "Pudozhsky District": "RUS:relation-1020364",
    "Segezhsky District": "RUS:relation-1020365",
    "Костомукшский муниципальный округ": "RUS:relation-1020366",
    "Pryazhinsky District": "RUS:relation-1020367",
    "Kalevala District": "RUS:relation-1020368",
    "Loukhsky District": "RUS:relation-1020369",
    "Sortavala Urban Okrug": "RUS:relation-1020370",
    "Suojärvi District": "RUS:relation-1020371",
    "Медвежьегорский муниципальный округ": "RUS:relation-1020372",
    "Муезерский муниципальный округ": "RUS:relation-1020373",
    "Сосновоборская городская": "RUS:relation-390099",
    "Ломоносовская": "RUS:relation-391133",
    "Кингисеппская": "RUS:relation-393909",
    "Сланцевская": "RUS:relation-393977",
    "Кировская": "RUS:relation-1116466",
    "Приозерская": "RUS:relation-1117608",
    "Тихвинская": "RUS:relation-1118633",
    "Подпорожская": "RUS:relation-1118829",
    "Лодейнопольская": "RUS:relation-1124135",
    "Бокситогорская": "RUS:relation-1127515",
    "Киришская": "RUS:relation-1127562",
    "Волховская": "RUS:relation-1128773",
    "Тосненская": "RUS:relation-1128809",
    "Гатчинская": "RUS:relation-1130269",
    "Лужская": "RUS:relation-1130439",
    "Волосовская": "RUS:relation-1145712",
    "Всеволожская": "RUS:relation-1162549",
    "Выборгская": "RUS:relation-1162550",
    "Ковдорская": "RUS:relation-1029112",
    "Оленегорская": "RUS:relation-1029128",
    "Мончегорская": "RUS:relation-1029131",
    "Кандалакшская": "RUS:relation-1029133",
    "Мурманская": "RUS:relation-1029489",
    "Видяевская": "RUS:relation-1029772",
    "Печенгская": "RUS:relation-1043206",
    "Островнинская": "RUS:relation-1043207",
    "Заозерская": "RUS:relation-1043209",
    "Кольская": "RUS:relation-1043325",
    "Терская": "RUS:relation-1043400",
    "Апатитская": "RUS:relation-1043402",
    "МурманскаяКировская": "RUS:relation-1043404",
    "Полярнозоринская": "RUS:relation-1043549",
    "ТИК ЗАТО Александровск": "RUS:relation-1043558",
    "Североморская": "RUS:relation-1046992",
    "Ловозерская": "RUS:relation-1047010",
    "Kolpinsky District": "RUS:relation-337424",
    "Pushkinsky District": "RUS:relation-338635",
    "Moskovsky District": "RUS:relation-338636",
    "Krasnoselsky District": "RUS:relation-363103",
    "Petrodvortsovy District": "RUS:relation-367375",
    "Nevsky District": "RUS:relation-368287",
    "Frunzensky District": "RUS:relation-369514",
    "Admiralteysky District": "RUS:relation-1114193",
    "Vasileostrovsky District": "RUS:relation-1114252",
    "vyborsky_somewhere_else": "RUS:relation-1114354",
    "Kalininsky District": "RUS:relation-1114806",
    "kirov": "RUS:relation-1114809",
    "Krasnogvardeysky District": "RUS:relation-1114895",
    "Tsentralny District": "RUS:relation-1114902",
    "Petrogradsky District": "RUS:relation-1114905",
    "Kronshtadtsky District": "RUS:relation-1115082",
    "Kurortny District": "RUS:relation-1115366",
    "Primorsky District": "RUS:relation-1115367",
};

    const CANDIDATE_PALETTE = [
        '#0a0f79',
        '#cf1010',
        '#f3a408',
        '#4c16b5',
        '#08c930',
        '##bd4b00'
    ];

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

    const width = 900;
    const height = 900;

    let features = $state.raw([]);
    let resultsByGeoId = $state.raw({});
    let hovered = $state.raw(null);
    let selected = $state.raw(null);
    let electionStatus = $state('Loading election data...');

    const active = $derived(hovered ?? selected);

    const activeResult = $derived(
        active
            ? resultsByGeoId[String(active.properties.id)] ?? null
            : null
    );

    const countryCount = $derived(
        new Set(features.map((feature) => feature.properties.country)).size
    );

    const winnerNames = $derived(
        [...new Set(
            Object.values(resultsByGeoId).map((result) => result.winner)
        )].sort()
    );

    const winnerLegend = $derived(
        winnerNames.map((name, index) => ({
            name,
            color: CANDIDATE_PALETTE[index % CANDIDATE_PALETTE.length]
        }))
    );

    const crosswalkByDistrict = new Map(
        Object.entries(SAGE_DISTRICT_TO_GEO_ID).map(([name, id]) => [
            normalize(name),
            id
        ])
    );

    function normalize(value) {
        return String(value ?? '')
            .replace(/^\uFEFF/, '')
            .trim()
            .toLowerCase()
            .normalize('NFD')
            .replace(/\p{M}/gu, '')
            .replace(/[^\p{L}\p{N}]/gu, '');
    }

    function districtKey(admin1, admin2) {
        return `${normalize(admin1)}|${normalize(admin2)}`;
    }

    function parseCsv(text) {
        const rows = [];
        let row = [];
        let field = '';
        let quoted = false;

        for (let i = 0; i < text.length; i++) {
            const char = text[i];

            if (quoted) {
                if (char === '"' && text[i + 1] === '"') {
                    field += '"';
                    i++;
                } else if (char === '"') {
                    quoted = false;
                } else {
                    field += char;
                }
            } else if (char === '"') {
                quoted = true;
            } else if (char === ',') {
                row.push(field);
                field = '';
            } else if (char === '\n') {
                row.push(field);
                rows.push(row);
                row = [];
                field = '';
            } else if (char !== '\r') {
                field += char;
            }
        }

        if (field.length || row.length) {
            row.push(field);
            rows.push(row);
        }

        const headers = rows.shift()?.map((header, index) =>
            (index === 0 ? header.replace(/^\uFEFF/, '') : header).trim()
        ) ?? [];

        return rows
            .filter((values) => values.some((value) => value.trim() !== ''))
            .map((values) => Object.fromEntries(
                headers.map((header, index) => [
                    header,
                    values[index]?.trim() ?? ''
                ])
            ));
    }

    function getValue(row, configured, alternatives = []) {
        for (const key of [configured, ...alternatives]) {
            if (key && row[key] !== undefined && row[key] !== '') {
                return row[key];
            }
        }

        return null;
    }

    function parseVotes(value) {
        const parsed = Number(
            String(value ?? '').replace(/[^\d.-]/g, '')
        );

        return Number.isFinite(parsed) ? parsed : 0;
    }

    function candidateColor(candidate) {
        const index = winnerNames.indexOf(candidate);

        return index < 0
            ? '#cbd3da'
            : CANDIDATE_PALETTE[index % CANDIDATE_PALETTE.length];
    }

    function fixWinding(feature) {
        if (geoArea(feature) <= 2 * Math.PI) {
            return feature;
        }

        const geometry = feature.geometry;

        const reverseRings = (polygon) =>
            polygon.map((ring) => ring.slice().reverse());

        return {
            ...feature,
            geometry: geometry.type === 'Polygon'
                ? {
                    type: 'Polygon',
                    coordinates: reverseRings(geometry.coordinates)
                }
                : {
                    type: 'MultiPolygon',
                    coordinates: geometry.coordinates.map(reverseRings)
                }
        };
    }

    async function loadElectionResults() {
        try {
            electionStatus = 'Loading election CSV...';

            const response = await fetch(ELECTION_CSV);

            if (!response.ok) {
                throw new Error(`CSV request failed: ${response.status}`);
            }

            const csvText = await response.text();
            const rows = parseCsv(csvText);

            if (!rows.length) {
                throw new Error('The CSV contains no data rows.');
            }

            const totals = new Map();

            for (const row of rows) {
                const year = Number(
                    getValue(row, SAGE_FIELDS.year, ['Year'])
                );

                if (year && year !== 2024) {
                    continue;
                }

                const electionType = normalize(
                    getValue(
                        row,
                        SAGE_FIELDS.electionType,
                        ['Election', 'type']
                    ) ?? ''
                );

                if (
                    electionType &&
                    !electionType.includes('presidential') &&
                    !electionType.includes('president') &&
                    !electionType.includes('президент')
                ) {
                    continue;
                }

                const admin1 = getValue(
                    row,
                    SAGE_FIELDS.admin1,
                    ['NAME1_b']
                );

                const admin2 = getValue(
                    row,
                    SAGE_FIELDS.admin2,
                    ['NAME2_b']
                );

                const candidate = getValue(
                    row,
                    SAGE_FIELDS.candidate,
                    ['candidate_b', 'Candidate']
                );

                const votes = parseVotes(
                    getValue(row, SAGE_FIELDS.votes, ['Votes'])
                );

                if (!admin1 || !admin2 || !candidate || votes <= 0) {
                    continue;
                }

                const key = districtKey(admin1, admin2);

                if (!totals.has(key)) {
                    totals.set(key, {
                        admin1,
                        admin2,
                        candidates: new Map()
                    });
                }

                const district = totals.get(key);
                const candidateKey = normalize(candidate);
                const existing = district.candidates.get(candidateKey);

                if (existing) {
                    existing.votes += votes;
                } else {
                    district.candidates.set(candidateKey, {
                        name: candidate,
                        votes
                    });
                }
            }

            console.log('Grouped SAGE districts:', totals.size);

            // Index Russian level-2 boundary features by normalized name.
            const featuresByName = new Map();
            const featuresById = new Map();

            for (const feature of features) {
                const properties = feature.properties;

                if (String(properties.country).toUpperCase() !== 'RUS') {
                    continue;
                }

                const id = String(properties.id);
                const name = normalize(properties.name);

                // Index every Russian feature by its exact ID.
                featuresById.set(id, feature);

                // Only use level-2 features for fallback name matching.
                if (Number(properties.level) === 2) {
                    if (!featuresByName.has(name)) {
                        featuresByName.set(name, []);
                    }

                    featuresByName.get(name).push(feature);
                }
            }

            // Aggregate SAGE districts by their destination GeoJSON ID.
            // This is important when several source districts share one polygon.
            const aggregated = new Map();

            let unmatched = 0;
            let crosswalkMatches = 0;
            let nameMatches = 0;

            for (const [key, district] of totals) {
                const overrideId = crosswalkByDistrict.get(
                    normalize(district.admin2)
                );

                const nameMatchesForDistrict =
                    featuresByName.get(normalize(district.admin2)) ?? [];

                const geoId = overrideId ?? (
                    nameMatchesForDistrict.length === 1
                        ? String(nameMatchesForDistrict[0].properties.id)
                        : null
                );

                if (!geoId || !featuresById.has(geoId)) {
                    unmatched++;
                    continue;
                }

                if (overrideId) {
                    crosswalkMatches++;
                } else {
                    nameMatches++;
                }

                if (!aggregated.has(geoId)) {
                    aggregated.set(geoId, {
                        candidates: new Map(),
                        districts: [],
                        admin1: district.admin1
                    });
                }

                const region = aggregated.get(geoId);

                region.districts.push(district.admin2);

                for (const candidate of district.candidates.values()) {
                    const candidateKey = normalize(candidate.name);
                    const existing = region.candidates.get(candidateKey);

                    if (existing) {
                        existing.votes += candidate.votes;
                    } else {
                        region.candidates.set(candidateKey, {
                            name: candidate.name,
                            votes: candidate.votes
                        });
                    }
                }
            }

            // Calculate the winner only after all source districts
            // belonging to a GeoJSON polygon have been aggregated.
            const nextResults = {};

            for (const [geoId, region] of aggregated) {
                const candidates = [...region.candidates.values()]
                    .sort((a, b) => b.votes - a.votes);

                if (!candidates.length) {
                    continue;
                }

                const winner = candidates[0];

                const totalVotes = candidates.reduce(
                    (sum, candidate) => sum + candidate.votes,
                    0
                );

                nextResults[geoId] = {
                    winner: winner.name,
                    votes: winner.votes,
                    totalVotes,
                    voteShare: totalVotes > 0
                        ? winner.votes / totalVotes * 100
                        : 0,
                    year: 2024,
                    admin1: region.admin1,
                    districts: region.districts
                };
            }

            resultsByGeoId = nextResults;

            const matched = Object.keys(nextResults).length;

            electionStatus =
                `${matched} regions matched; ${unmatched} districts unmatched. ` +
                `${crosswalkMatches} crosswalk matches; ${nameMatches} name matches.`;

            console.log('Election results by GeoJSON ID:', resultsByGeoId);
            console.log('Election matching status:', electionStatus);

            if (matched === 0) {
                console.warn(
                    'No election regions matched. Check the CSV fields and GeoJSON IDs.'
                );
            }
        } catch (error) {
            console.error('Could not load election results:', error);
            electionStatus = `Could not load election data: ${error.message}`;
        }
    }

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

    onMount(async () => {
        try {
            const response = await fetch('/boundaries.geojson', {
                cache: 'no-store'
            });

            if (!response.ok) {
                throw new Error(
                    `Boundary request failed: ${response.status}`
                );
            }

            console.log('Boundary URL:', response.url);
            console.log('Boundary response status:', response.status);
            console.log('Boundary ETag:', response.headers.get('etag'));

            const geojson = await response.json();

            if (!Array.isArray(geojson.features)) {
                throw new Error('The GeoJSON has no features array.');
            }

            features = geojson.features.map(fixWinding);

            const russianFeatures = features.filter(
                feature =>
                    String(feature.properties.country).toUpperCase() === 'RUS'
            );

            const loadedIds = new Set(
                russianFeatures.map(feature => String(feature.properties.id))
            );

            await loadElectionResults();
        } catch (error) {
            console.error('Could not load map boundaries:', error);
            electionStatus = `Could not load map: ${error.message}`;
        }
    });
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
                        · {Number(active.properties.level) === 2 ? 'District' : 'Region'}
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

                <div class="result">
                    <span class="result-label">Reported winner</span>
                    <span class="result-value">
                        {activeResult?.winner ?? '—'}
                    </span>
                </div>

                <div class="result">
                    <span class="result-label">Vote share</span>
                    <span class="result-value">
                        {activeResult
                            ? `${activeResult.voteShare.toFixed(2)}%`
                            : '—'}
                    </span>
                </div>

                <div class="result">
                    <span class="result-label">Election year</span>
                    <span class="result-value">
                        {activeResult?.year ?? '—'}
                    </span>
                </div>

                <p class="data-note">
                    {#if activeResult}
                        {activeResult.votes.toLocaleString()} votes for
                        {activeResult.winner}.
                        {#if activeResult.districts.length > 1}
                            Aggregated from {activeResult.districts.length} districts.
                        {/if}
                    {:else}
                        {electionStatus}
                    {/if}
                </p>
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

            {#if winnerLegend.length}
                <div class="divider"></div>

                <section class="legend-panel">
                    <p class="section-label">Reported winners</p>

                    <div class="legend">
                        {#each winnerLegend as item}
                            <div class="legend-item">
                                <span
                                    class="legend-swatch"
                                    style:background-color={item.color}
                                ></span>
                                <span>{item.name}</span>
                            </div>
                        {/each}
                    </div>
                </section>
            {/if}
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

                            <g class="fills">
                                {#each features as feature (feature.properties.id)}
                                    {@const result = resultsByGeoId[String(feature.properties.id)]}

                                    <path
                                        d={path(feature)}
                                        style:fill={hovered === feature
                                            ? `color-mix(in srgb, var(--accent-tint) 35%, ${result ? candidateColor(result.winner) : 'var(--land)'})`
                                            : result
                                                ? candidateColor(result.winner)
                                                : 'var(--land)'}
                                        onmouseenter={() => (hovered = feature)}
                                        onmouseleave={() => (hovered = null)}
                                        onclick={() => pick(feature)}
                                    />
                                {/each}
                            </g>

                            <g class="borders">
                                {#each features as feature (feature.properties.id)}
                                    <path
                                        d={path(feature)}
                                        class:l2={Number(feature.properties.level) === 2}
                                    />
                                {/each}
                            </g>

                            {#if hovered}
                                <path class="hl" d={path(hovered)} />
                            {/if}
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
                        <path
                            d="M28 10l5 18h-10z"
                            fill="currentColor"
                            stroke="none"
                        />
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
                {:else}
                    <p class="loading">Loading map boundaries...</p>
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
        --ink-soft: #3361a1;
        --rule: rgba(32, 43, 59, 0.1);
        --rule-strong: rgba(32, 43, 59, 0.2);

        --paper: #f4f3ef;
        --surface: rgba(255, 255, 255, 0.91);

        --sea: #e5ebef;
        --grid: rgba(48, 65, 83, 0.09);
        --land: #cbd3da;
        --edge: #b4bdc4;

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

    .workspace {
        display: grid;
        grid-template-columns: minmax(250px, 0.34fr) minmax(0, 1fr);
        gap: 1rem;
        flex: 1;
        min-height: 0;
        margin-bottom: var(--pad);
    }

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
        overflow-wrap: anywhere;
    }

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

    .legend {
        display: flex;
        flex-direction: column;
        gap: 0.65rem;
    }

    .legend-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        min-width: 0;
        color: var(--ink-soft);
        font-size: 0.75rem;
    }

    .legend-swatch {
        width: 0.8rem;
        height: 0.8rem;
        flex: 0 0 auto;
        border-radius: 2px;
    }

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

    .fills path {
        stroke: none;
        cursor: pointer;
        transition: fill 0.1s;
    }

    .borders path {
        fill: none;
        stroke: var(--edge);
        stroke-width: 0.9;
        stroke-linejoin: round;
        vector-effect: non-scaling-stroke;
        pointer-events: none;
    }

    .borders path.l2 {
        stroke-width: 0.6;
    }

    .hl {
        fill: none;
        stroke: var(--accent);
        stroke-width: 1.5;
        vector-effect: non-scaling-stroke;
        pointer-events: none;
    }

    .layer path.hovered {
        stroke: var(--accent);
        stroke-width: 1.8;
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

    .loading {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: var(--ink-soft);
        font-family: var(--mono);
        font-size: 0.8rem;
    }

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
