import React, { useState } from "react";
import API from "../api/api";

function Register() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");

    const handleRegister = async () => {
        try {
            const res = await API.post(
                `/users/register?email=${email}&password=${password}`
            );
            alert("User Registered");
        } catch (err) {
            console.log(err);
        }
    };

    return (
        <div>
            <h2>Register</h2>
            <input placeholder="Email" onChange={(e) => setEmail(e.target.value)} />
            <input placeholder="Password" type="password" onChange={(e) => setPassword(e.target.value)} />
            <button onClick={handleRegister}>Register</button>
        </div>
    );
}

export default Register;