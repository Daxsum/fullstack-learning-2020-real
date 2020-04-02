import React from 'react';

// Component that receives props
function Greeting(props) {
    return (
        <div>
            <h2>Hello, {props.name}!</h2>
            <p>You are {props.age} years old.</p>
        </div>
    );
}

// Component with destructured props
function UserCard({ name, email, role }) {
    return (
        <div className="user-card">
            <h3>{name}</h3>
            <p>Email: {email}</p>
            <p>Role: {role}</p>
        </div>
    );
}

// Component with default props
function Button({ text = "Click me", color = "blue" }) {
    return (
        <button style={{ backgroundColor: color }}>
            {text}
        </button>
    );
}

// Parent component using props
function App() {
    return (
        <div>
            <h1>Props Examples</h1>

            <Greeting name="John" age={25} />
            <Greeting name="Jane" age={30} />

            <UserCard
                name="Bob Smith"
                email="bob@example.com"
                role="Developer"
            />

            <Button text="Submit" color="green" />
            <Button text="Cancel" color="red" />
            <Button />  {/* Uses default props */}
        </div>
    );
}

export default App;