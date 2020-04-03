import React, { useState } from 'react';

function Counter() {
    // useState returns [currentValue, setterFunction]
    const [count, setCount] = useState(0);

    const increment = () => {
        setCount(count + 1);
    };

    const decrement = () => {
        setCount(count - 1);
    };

    const reset = () => {
        setCount(0);
    };

    return (
        <div className="counter">
            <h2>Counter: {count}</h2>
            <button onClick={increment}>+</button>
            <button onClick={decrement}>-</button>
            <button onClick={reset}>Reset</button>
        </div>
    );
}

function NameForm() {
    const [name, setName] = useState('');

    return (
        <div>
            <h2>Hello, {name || 'Stranger'}!</h2>
            <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="Enter your name"
            />
        </div>
    );
}

function ToggleSwitch() {
    const [isOn, setIsOn] = useState(false);

    return (
        <div>
            <h2>Switch is {isOn ? 'ON' : 'OFF'}</h2>
            <button onClick={() => setIsOn(!isOn)}>
                Toggle
            </button>
        </div>
    );
}

function App() {
    return (
        <div>
            <h1>State Examples</h1>
            <Counter />
            <NameForm />
            <ToggleSwitch />
        </div>
    );
}

export default App;