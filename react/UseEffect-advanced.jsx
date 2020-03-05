import React, { useState, useEffect } from 'react';

function DataFetcher() {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        let mounted = true;

        async function fetchData() {
            try {
                const response = await fetch('https://api.example.com/data');
                const json = await response.json();

                if (mounted) {
                    setData(json);
                    setLoading(false);
                }
            } catch (err) {
                if (mounted) {
                    setError(err.message);
                    setLoading(false);
                }
            }
        }

        fetchData();

        return () => {
            mounted = false; // Cleanup
        };
    }, []); // Empty dependency array - runs once

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error: {error}</div>;
    return <div>Data: {JSON.stringify(data)}</div>;
}

function Timer() {
    const [seconds, setSeconds] = useState(0);

    useEffect(() => {
        const interval = setInterval(() => {
            setSeconds(s => s + 1);
        }, 1000);

        return () => clearInterval(interval); // Cleanup
    }, []);

    return <div>Seconds: {seconds}</div>;
}

export { DataFetcher, Timer };
