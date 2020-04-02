import React from 'react';

function JSXExamples() {
    // JSX allows us to write HTML-like code in JavaScript

    const name = "John Doe";
    const age = 25;
    const isStudent = true;

    // JavaScript expressions in JSX use curly braces
    const greeting = <h1>Hello, {name}!</h1>;

    // JSX can include any JavaScript expression
    const mathResult = <p>2 + 2 = {2 + 2}</p>;

    // Conditional rendering
    const status = <p>You are {isStudent ? "a student" : "not a student"}</p>;

    // Multiple elements must be wrapped
    return (
        <div className="jsx-examples">
            {greeting}
            <p>Age: {age}</p>
            {mathResult}
            {status}

            {/* JSX Comments look like this */}

            {/* Inline styles use objects */}
            <p style={{ color: 'blue', fontSize: '20px' }}>
                Styled text
            </p>

            {/* className instead of class */}
            <div className="container">
                <p>JSX uses className instead of class</p>
            </div>

            {/* Self-closing tags must have / */}
            <img src="photo.jpg" alt="Example" />
            <input type="text" />
            <br />
        </div>
    );
}

export default JSXExamples;