import React, { useState, useEffect } from 'react';

const Dashboard = () => {
    const [candidates, setCandidates] = useState([]);
    const [filter, setFilter] = useState("All");

    useEffect(() => {
        fetch('/api/candidates').then(res => res.json()).then(data => setCandidates(data));
    }, []);

    const filtered = candidates.filter(c => filter === "All" || c.stage === filter);

    return (
        <div className="p-6">
            <h1 className="text-3xl font-bold mb-6">Recruitment Pipeline</h1>
            <div className="mb-4 space-x-2">
                {["All", "ATS", "Technical", "HR", "Scheduled"].map(stage => (
                    <button 
                        key={stage}
                        onClick={() => setFilter(stage)}
                        className={`px-4 py-2 rounded-full ${filter === stage ? 'bg-blue-600 text-white' : 'bg-gray-200'}`}
                    >
                        {stage}
                    </button>
                ))}
            </div>
            <table className="min-w-full bg-white rounded-lg overflow-hidden shadow">
                <thead className="bg-gray-100">
                    <tr>
                        <th className="px-6 py-3 text-left">Name</th>
                        <th className="px-6 py-3 text-left">ATS Score</th>
                        <th className="px-6 py-3 text-left">Stage</th>
                        <th className="px-6 py-3 text-left">Last Update</th>
                    </tr>
                </thead>
                <tbody>
                    {filtered.map(candidate => (
                        <tr key={candidate.id} className="border-t">
                            <td className="px-6 py-4">{candidate.name}</td>
                            <td className="px-6 py-4 font-semibold">{candidate.ats_score}%</td>
                            <td className="px-6 py-4">
                                <span className="px-2 py-1 rounded bg-yellow-100 text-yellow-800 text-xs">
                                    {candidate.stage}
                                </span>
                            </td>
                            <td className="px-6 py-4 text-gray-500">{candidate.updated_at}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};
