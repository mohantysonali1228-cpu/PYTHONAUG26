
import React, { useState } from 'react';

function Register() {

    const [formData, setFormData] = useState({
        username: '',
        email: '',
        password: ''
    });

    const [message, setMessage] = useState('');
    const [errors, setErrors] = useState({});

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();

        setMessage('');
        setErrors({});

        try {
            const response = await fetch(
                'http://127.0.0.1:8000/api/register/',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(formData)
                }
            );

            const data = await response.json();

            if (response.status === 201) {

                localStorage.setItem('token', data.token);

                setMessage(data.message);

                setFormData({
                    username: '',
                    email: '',
                    password: ''
                });

            } else if (response.status === 400) {

                setErrors(data);

            } else {
                setMessage('Something went wrong!');
            }

        } catch (error) {
            setMessage('Server connection failed!');
            console.log(error);
        }
    };

    return (
        <div>
            <h2>Register Form</h2>

            <form onSubmit={handleSubmit}>

                <input
                    type="text"
                    name="username"
                    placeholder="Enter Username"
                    value={formData.username}
                    onChange={handleChange}
                />

                <br /><br />

                <input
                    type="email"
                    name="email"
                    placeholder="Enter Email"
                    value={formData.email}
                    onChange={handleChange}
                />

                <br /><br />

                <input
                    type="password"
                    name="password"
                    placeholder="Enter Password"
                    value={formData.password}
                    onChange={handleChange}
                />

                <br /><br />

                <button type="submit">
                    Register
                </button>

            </form>

            <p style={{ color: 'green' }}>{message}</p>

            {Object.entries(errors).map(([field, error]) => (
                <p key={field} style={{ color: 'red' }}>
                    {field}: {Array.isArray(error) ? error.join(', ') : error}
                </p>
            ))}

        </div>
    );
}

export default Register;
