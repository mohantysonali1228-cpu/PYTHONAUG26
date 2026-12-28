
import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

const Login = () => {

    const navigate = useNavigate();

    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");

    const handleSubmit = async (e) => {
        e.preventDefault();

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/api/login/",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        username: username,
                        password: password
                    })
                }
            );

            const data = await response.json();

            if (response.ok && data.status) {

                // Store token
                localStorage.setItem("token", data.token);

                // Store user details
                localStorage.setItem("user_id", data.user_id);
                localStorage.setItem("username", data.username);
                localStorage.setItem("email", data.email);

                alert("Login Successful!");

                navigate("/dashboard");

            } else {
                setError(data.message || "Invalid Login Details");
            }

        } catch (error) {
            console.log(error);
            setError("Server connection failed");
        }
    };

    return (
        <div className="flex justify-center items-center min-h-screen">

            <form
                onSubmit={handleSubmit}
                className="border p-8 rounded-xl w-96 shadow-lg"
            >

                <h1 className="text-2xl font-bold text-center mb-5">
                    Login Form
                </h1>

                {error && (
                    <p className="text-red-600 mb-3">{error}</p>
                )}

                <input
                    type="text"
                    placeholder="Enter Username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    className="border p-3 w-full mb-4 rounded"
                    required
                />

                <input
                    type="password"
                    placeholder="Enter Password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    className="border p-3 w-full mb-4 rounded"
                    required
                />

                <button
                    type="submit"
                    className="bg-green-600 text-white px-10 py-3 w-full rounded"
                >
                    Login
                </button>

            </form>

        </div>
    );
};

export default Login;
