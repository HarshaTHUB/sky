import React, { useState, useEffect, useRef } from 'react';

const Interview = ({ candidateId }) => {
    const [question, setQuestion] = useState("");
    const [answer, setAnswer] = useState("");
    const [timeLeft, setTimeLeft] = useState(30);
    const [socket, setSocket] = useState(null);
    const timerRef = useRef(null);

    useEffect(() => {
        const ws = new WebSocket(`ws://localhost:8000/ws/interview/${candidateId}`);
        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            if (data.question) {
                setQuestion(data.question);
                setAnswer("");
                setTimeLeft(30);
            }
        };
        setSocket(ws);
        return () => ws.close();
    }, [candidateId]);

    useEffect(() => {
        if (timeLeft > 0) {
            timerRef.current = setTimeout(() => setTimeLeft(timeLeft - 1), 1000);
        } else if (timeLeft === 0 && socket) {
            submitAnswer();
        }
        return () => clearTimeout(timerRef.current);
    }, [timeLeft]);

    const submitAnswer = () => {
        if (socket) {
            socket.send(answer || "No answer provided");
            clearTimeout(timerRef.current);
        }
    };

    return (
        <div className="p-8 max-w-2xl mx-auto bg-white shadow-lg rounded-xl">
            <div className="flex justify-between items-center mb-4">
                <h2 className="text-xl font-bold">Technical Interview</h2>
                <span className={`text-2xl font-mono ${timeLeft < 10 ? 'text-red-500' : 'text-blue-600'}`}>
                    00:{timeLeft < 10 ? `0${timeLeft}` : timeLeft}
                </span>
            </div>
            <p className="text-gray-700 text-lg mb-6">{question || "Waiting for question..."}</p>
            <textarea
                className="w-full p-4 border rounded-lg focus:ring-2 focus:ring-blue-500"
                rows="4"
                value={answer}
                onChange={(e) => setAnswer(e.target.value)}
                onPaste={(e) => e.preventDefault()} // REQUIREMENT: Disable Copy-Paste
                placeholder="Type your response here..."
            />
            <button 
                onClick={submitAnswer}
                className="mt-4 bg-blue-600 text-white px-6 py-2 rounded-md hover:bg-blue-700 transition"
            >
                Submit Answer
            </button>
        </div>
    );
};

export default Interview;
