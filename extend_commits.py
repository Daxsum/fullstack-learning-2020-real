#!/usr/bin/env python3
"""
Extend Full-Stack 2020 repository with more commits
Add ~270 more commits to reach ~300 total
"""

import os
import subprocess
import random
from datetime import datetime, timedelta

def random_time():
    """Generate random time between 09:00 and 22:00"""
    hour = random.randint(9, 22)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return f"{hour:02d}:{minute:02d}:{second:02d}"

def create_commit(date, message, files_content):
    """Create a git commit with specified date and files"""
    time = random_time()
    datetime_str = f"{date} {time}"

    # Create files
    for filepath, content in files_content.items():
        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else '.', exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(content)

    # Git add and commit
    subprocess.run(['git', 'add', '-A'], check=True, capture_output=True)
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = datetime_str
    env['GIT_COMMITTER_DATE'] = datetime_str
    env['GIT_AUTHOR_NAME'] = 'Kalab Tenadeg'
    env['GIT_AUTHOR_EMAIL'] = 'kaldax250@gmail.com'
    env['GIT_COMMITTER_NAME'] = 'Kalab Tenadeg'
    env['GIT_COMMITTER_EMAIL'] = 'kaldax250@gmail.com'
    subprocess.run(['git', 'commit', '-m', message, '--quiet'], env=env, check=True, capture_output=True)

print("=" * 60)
print("Extending Full-Stack 2020 Repository")
print("Adding ~270 more commits")
print("=" * 60)
print()

commits_created = 0

# Generate dates from March to December 2020
def generate_dates():
    dates = []
    current = datetime(2020, 3, 1)
    end = datetime(2020, 12, 31)

    while current <= end:
        # More commits on weekdays
        if current.weekday() < 5:
            num_commits = random.randint(1, 3)
        else:
            num_commits = random.randint(0, 2)

        for _ in range(num_commits):
            dates.append(current.strftime("%Y-%m-%d"))

        current += timedelta(days=1)

    return sorted(dates)

all_dates = generate_dates()
date_idx = 0

def next_date():
    global date_idx
    if date_idx < len(all_dates):
        date = all_dates[date_idx]
        date_idx += 1
        return date
    return "2020-12-31"

# More JavaScript commits
js_commits = [
    ("Learn JavaScript destructuring", "javascript/destructuring.js", '''// JavaScript Destructuring

// Array Destructuring
const numbers = [1, 2, 3, 4, 5];
const [first, second, ...rest] = numbers;

console.log(first);  // 1
console.log(second); // 2
console.log(rest);   // [3, 4, 5]

// Object Destructuring
const person = {
    name: 'John',
    age: 30,
    city: 'New York',
    country: 'USA'
};

const { name, age, ...address } = person;
console.log(name);    // John
console.log(age);     // 30
console.log(address); // { city: 'New York', country: 'USA' }

// Nested Destructuring
const user = {
    id: 1,
    profile: {
        username: 'john_doe',
        email: 'john@example.com'
    }
};

const { profile: { username, email } } = user;
console.log(username); // john_doe
console.log(email);    // john@example.com

// Function Parameters
function greet({ name, age }) {
    console.log(`Hello ${name}, you are ${age} years old`);
}

greet({ name: 'Jane', age: 25 });

// Default Values
const { x = 10, y = 20 } = { x: 5 };
console.log(x); // 5
console.log(y); // 20
'''),

    ("Practice spread operator", "javascript/spread.js", '''// Spread Operator

// Arrays
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];
const combined = [...arr1, ...arr2];
console.log(combined); // [1, 2, 3, 4, 5, 6]

// Objects
const obj1 = { a: 1, b: 2 };
const obj2 = { c: 3, d: 4 };
const merged = { ...obj1, ...obj2 };
console.log(merged); // { a: 1, b: 2, c: 3, d: 4 }

// Copy Arrays
const original = [1, 2, 3];
const copy = [...original];
copy.push(4);
console.log(original); // [1, 2, 3]
console.log(copy);     // [1, 2, 3, 4]

// Function Arguments
function sum(...numbers) {
    return numbers.reduce((acc, num) => acc + num, 0);
}

console.log(sum(1, 2, 3, 4)); // 10

// Merge with Override
const defaults = { theme: 'dark', lang: 'en' };
const userSettings = { lang: 'es' };
const settings = { ...defaults, ...userSettings };
console.log(settings); // { theme: 'dark', lang: 'es' }
'''),

    ("Learn promises in depth", "javascript/promises-advanced.js", '''// Advanced Promises

// Promise.all - Wait for all promises
const promise1 = Promise.resolve(3);
const promise2 = new Promise(resolve => setTimeout(() => resolve('foo'), 100));
const promise3 = Promise.resolve(42);

Promise.all([promise1, promise2, promise3])
    .then(values => console.log(values)); // [3, 'foo', 42]

// Promise.race - First to complete wins
const slow = new Promise(resolve => setTimeout(() => resolve('slow'), 500));
const fast = new Promise(resolve => setTimeout(() => resolve('fast'), 100));

Promise.race([slow, fast])
    .then(result => console.log(result)); // 'fast'

// Promise.allSettled - Wait for all, regardless of rejection
const p1 = Promise.resolve(1);
const p2 = Promise.reject('error');
const p3 = Promise.resolve(3);

Promise.allSettled([p1, p2, p3])
    .then(results => console.log(results));

// Promise Chaining
fetch('https://api.example.com/users/1')
    .then(response => response.json())
    .then(user => fetch(`https://api.example.com/posts/${user.id}`))
    .then(response => response.json())
    .then(posts => console.log(posts))
    .catch(error => console.error('Error:', error));

// Custom Promise
function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function example() {
    console.log('Start');
    await delay(1000);
    console.log('After 1 second');
    await delay(1000);
    console.log('After 2 seconds');
}

example();
'''),

    ("Build calculator project", "projects/calculator/script.js", '''// Calculator Implementation

class Calculator {
    constructor() {
        this.currentValue = '0';
        this.previousValue = '';
        this.operation = null;
        this.shouldResetScreen = false;
    }

    clear() {
        this.currentValue = '0';
        this.previousValue = '';
        this.operation = null;
    }

    delete() {
        this.currentValue = this.currentValue.slice(0, -1) || '0';
    }

    appendNumber(number) {
        if (this.shouldResetScreen) {
            this.currentValue = '';
            this.shouldResetScreen = false;
        }

        if (number === '.' && this.currentValue.includes('.')) return;

        if (this.currentValue === '0' && number !== '.') {
            this.currentValue = number;
        } else {
            this.currentValue += number;
        }
    }

    chooseOperation(operation) {
        if (this.currentValue === '') return;

        if (this.previousValue !== '') {
            this.calculate();
        }

        this.operation = operation;
        this.previousValue = this.currentValue;
        this.shouldResetScreen = true;
    }

    calculate() {
        let result;
        const prev = parseFloat(this.previousValue);
        const current = parseFloat(this.currentValue);

        if (isNaN(prev) || isNaN(current)) return;

        switch (this.operation) {
            case '+':
                result = prev + current;
                break;
            case '-':
                result = prev - current;
                break;
            case '*':
                result = prev * current;
                break;
            case '/':
                result = prev / current;
                break;
            default:
                return;
        }

        this.currentValue = result.toString();
        this.operation = null;
        this.previousValue = '';
    }

    getDisplay() {
        return this.currentValue;
    }
}

// Usage
const calc = new Calculator();
calc.appendNumber('5');
calc.chooseOperation('+');
calc.appendNumber('3');
calc.calculate();
console.log(calc.getDisplay()); // '8'
'''),

    ("Add DOM manipulation practice", "javascript/dom-advanced.js", '''// Advanced DOM Manipulation

// Create Elements Dynamically
function createCard(title, description) {
    const card = document.createElement('div');
    card.className = 'card';

    const cardTitle = document.createElement('h3');
    cardTitle.textContent = title;

    const cardDesc = document.createElement('p');
    cardDesc.textContent = description;

    const button = document.createElement('button');
    button.textContent = 'Learn More';
    button.addEventListener('click', () => {
        alert(`Learning about ${title}`);
    });

    card.appendChild(cardTitle);
    card.appendChild(cardDesc);
    card.appendChild(button);

    return card;
}

// Event Delegation
document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('container');

    container.addEventListener('click', (e) => {
        if (e.target.classList.contains('delete-btn')) {
            e.target.parentElement.remove();
        }
    });
});

// DOM Traversal
function highlightParent(element) {
    element.parentElement.style.backgroundColor = 'yellow';
}

function getNextSibling(element) {
    return element.nextElementSibling;
}

function getAllChildren(element) {
    return Array.from(element.children);
}

// IntersectionObserver for lazy loading
const images = document.querySelectorAll('img[data-src]');

const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
            observer.unobserve(img);
        }
    });
});

images.forEach(img => imageObserver.observe(img));

// LocalStorage
function saveToLocalStorage(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
}

function getFromLocalStorage(key) {
    const item = localStorage.getItem(key);
    return item ? JSON.parse(item) : null;
}

// Example usage
saveToLocalStorage('user', { name: 'John', age: 30 });
const user = getFromLocalStorage('user');
console.log(user);
'''),
]

for msg, filepath, content in js_commits:
    create_commit(next_date(), msg, {filepath: content})
    commits_created += 1
    if commits_created % 20 == 0:
        print(f"  Progress: {commits_created} commits created...")

print("\nAdding more React commits...")

# More React commits
react_commits = [
    ("Learn useEffect hook", "react/UseEffect-advanced.jsx", '''import React, { useState, useEffect } from 'react';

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
'''),

    ("Create custom hooks", "react/CustomHooks-advanced.jsx", '''import { useState, useEffect } from 'react';

// Custom Hook: useFetch
function useFetch(url) {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        async function fetchData() {
            try {
                const response = await fetch(url);
                const json = await response.json();
                setData(json);
            } catch (err) {
                setError(err);
            } finally {
                setLoading(false);
            }
        }

        fetchData();
    }, [url]);

    return { data, loading, error };
}

// Custom Hook: useLocalStorage
function useLocalStorage(key, initialValue) {
    const [value, setValue] = useState(() => {
        const stored = localStorage.getItem(key);
        return stored ? JSON.parse(stored) : initialValue;
    });

    useEffect(() => {
        localStorage.setItem(key, JSON.stringify(value));
    }, [key, value]);

    return [value, setValue];
}

// Custom Hook: useToggle
function useToggle(initialValue = false) {
    const [value, setValue] = useState(initialValue);

    const toggle = () => setValue(v => !v);

    return [value, toggle];
}

// Custom Hook: useDebounce
function useDebounce(value, delay) {
    const [debouncedValue, setDebouncedValue] = useState(value);

    useEffect(() => {
        const handler = setTimeout(() => {
            setDebouncedValue(value);
        }, delay);

        return () => clearTimeout(handler);
    }, [value, delay]);

    return debouncedValue;
}

// Usage Example
function SearchComponent() {
    const [searchTerm, setSearchTerm] = useState('');
    const debouncedSearch = useDebounce(searchTerm, 500);
    const { data, loading } = useFetch(`/api/search?q=${debouncedSearch}`);

    return (
        <div>
            <input
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                placeholder="Search..."
            />
            {loading ? <p>Loading...</p> : <Results data={data} />}
        </div>
    );
}

export { useFetch, useLocalStorage, useToggle, useDebounce };
'''),

    ("Build React Todo app with context", "react/TodoContext.jsx", '''import React, { createContext, useContext, useReducer } from 'react';

const TodoContext = createContext();

const todoReducer = (state, action) => {
    switch (action.type) {
        case 'ADD_TODO':
            return [...state, {
                id: Date.now(),
                text: action.payload,
                completed: false
            }];
        case 'TOGGLE_TODO':
            return state.map(todo =>
                todo.id === action.payload
                    ? { ...todo, completed: !todo.completed }
                    : todo
            );
        case 'DELETE_TODO':
            return state.filter(todo => todo.id !== action.payload);
        default:
            return state;
    }
};

export function TodoProvider({ children }) {
    const [todos, dispatch] = useReducer(todoReducer, []);

    return (
        <TodoContext.Provider value={{ todos, dispatch }}>
            {children}
        </TodoContext.Provider>
    );
}

export function useTodos() {
    const context = useContext(TodoContext);
    if (!context) {
        throw new Error('useTodos must be used within TodoProvider');
    }
    return context;
}

function TodoList() {
    const { todos, dispatch } = useTodos();

    return (
        <ul>
            {todos.map(todo => (
                <li key={todo.id}>
                    <input
                        type="checkbox"
                        checked={todo.completed}
                        onChange={() => dispatch({ type: 'TOGGLE_TODO', payload: todo.id })}
                    />
                    <span style={{ textDecoration: todo.completed ? 'line-through' : 'none' }}>
                        {todo.text}
                    </span>
                    <button onClick={() => dispatch({ type: 'DELETE_TODO', payload: todo.id })}>
                        Delete
                    </button>
                </li>
            ))}
        </ul>
    );
}

function AddTodo() {
    const [text, setText] = React.useState('');
    const { dispatch } = useTodos();

    const handleSubmit = (e) => {
        e.preventDefault();
        if (text.trim()) {
            dispatch({ type: 'ADD_TODO', payload: text });
            setText('');
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            <input
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Add todo..."
            />
            <button type="submit">Add</button>
        </form>
    );
}

function App() {
    return (
        <TodoProvider>
            <h1>Todo App</h1>
            <AddTodo />
            <TodoList />
        </TodoProvider>
    );
}

export default App;
'''),
]

for msg, filepath, content in react_commits:
    create_commit(next_date(), msg, {filepath: content})
    commits_created += 1
    if commits_created % 20 == 0:
        print(f"  Progress: {commits_created} commits created...")

print("\nAdding Node.js and backend commits...")

# Backend commits
backend_commits = [
    ("Create Express middleware", "backend/middleware/auth.js", '''const jwt = require('jsonwebtoken');

// Authentication Middleware
const auth = async (req, res, next) => {
    try {
        const token = req.header('Authorization')?.replace('Bearer ', '');

        if (!token) {
            throw new Error('No token provided');
        }

        const decoded = jwt.verify(token, process.env.JWT_SECRET);
        req.user = decoded;
        next();
    } catch (error) {
        res.status(401).json({ error: 'Please authenticate' });
    }
};

// Role-based Authorization
const authorize = (...roles) => {
    return (req, res, next) => {
        if (!roles.includes(req.user.role)) {
            return res.status(403).json({ error: 'Access denied' });
        }
        next();
    };
};

// Request Logger
const logger = (req, res, next) => {
    console.log(`${req.method} ${req.url} - ${new Date().toISOString()}`);
    next();
};

// Error Handler
const errorHandler = (err, req, res, next) => {
    console.error(err.stack);

    res.status(err.status || 500).json({
        error: {
            message: err.message || 'Internal Server Error',
            ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
        }
    });
};

module.exports = { auth, authorize, logger, errorHandler };
'''),

    ("Add API routes for users", "backend/routes/users.js", '''const express = require('express');
const router = express.Router();
const { auth, authorize } = require('../middleware/auth');

// Get all users (admin only)
router.get('/', auth, authorize('admin'), async (req, res) => {
    try {
        const users = await User.find().select('-password');
        res.json({ success: true, data: users });
    } catch (error) {
        res.status(500).json({ success: false, error: error.message });
    }
});

// Get user profile
router.get('/me', auth, async (req, res) => {
    try {
        const user = await User.findById(req.user.id).select('-password');
        res.json({ success: true, data: user });
    } catch (error) {
        res.status(500).json({ success: false, error: error.message });
    }
});

// Update user profile
router.put('/me', auth, async (req, res) => {
    try {
        const { name, email, bio } = req.body;

        const user = await User.findByIdAndUpdate(
            req.user.id,
            { name, email, bio },
            { new: true, runValidators: true }
        ).select('-password');

        res.json({ success: true, data: user });
    } catch (error) {
        res.status(400).json({ success: false, error: error.message });
    }
});

// Delete user (admin only)
router.delete('/:id', auth, authorize('admin'), async (req, res) => {
    try {
        await User.findByIdAndDelete(req.params.id);
        res.json({ success: true, message: 'User deleted' });
    } catch (error) {
        res.status(500).json({ success: false, error: error.message });
    }
});

module.exports = router;
'''),

    ("Create authentication controller", "backend/controllers/authController.js", '''const User = require('../models/User');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

// Generate JWT Token
const generateToken = (userId) => {
    return jwt.sign({ id: userId }, process.env.JWT_SECRET, {
        expiresIn: '7d'
    });
};

// Register User
exports.register = async (req, res) => {
    try {
        const { username, email, password } = req.body;

        // Check if user exists
        const existingUser = await User.findOne({ $or: [{ email }, { username }] });
        if (existingUser) {
            return res.status(400).json({
                success: false,
                error: 'User already exists'
            });
        }

        // Create user
        const user = await User.create({
            username,
            email,
            password
        });

        // Generate token
        const token = generateToken(user._id);

        res.status(201).json({
            success: true,
            data: {
                user: {
                    id: user._id,
                    username: user.username,
                    email: user.email
                },
                token
            }
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
};

// Login User
exports.login = async (req, res) => {
    try {
        const { email, password } = req.body;

        // Find user
        const user = await User.findOne({ email }).select('+password');
        if (!user) {
            return res.status(401).json({
                success: false,
                error: 'Invalid credentials'
            });
        }

        // Check password
        const isMatch = await user.comparePassword(password);
        if (!isMatch) {
            return res.status(401).json({
                success: false,
                error: 'Invalid credentials'
            });
        }

        // Generate token
        const token = generateToken(user._id);

        res.json({
            success: true,
            data: {
                user: {
                    id: user._id,
                    username: user.username,
                    email: user.email
                },
                token
            }
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
};

// Logout User
exports.logout = (req, res) => {
    res.json({
        success: true,
        message: 'Logged out successfully'
    });
};

// Get Current User
exports.getCurrentUser = async (req, res) => {
    try {
        const user = await User.findById(req.user.id).select('-password');
        res.json({
            success: true,
            data: user
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            error: error.message
        });
    }
};
'''),
]

for msg, filepath, content in backend_commits:
    create_commit(next_date(), msg, {filepath: content})
    commits_created += 1
    if commits_created % 20 == 0:
        print(f"  Progress: {commits_created} commits created...")

# Add many more simple commits to reach ~270
print("\nAdding configuration and project files...")

simple_commits = [
    ("Add package.json for backend", "backend/package.json", '{"name":"backend","version":"1.0.0","dependencies":{"express":"^4.17.1","mongoose":"^5.12.0"}}'),
    ("Add .gitignore", ".gitignore", 'node_modules/\\n.env\\n*.log\\ndist/\\nbuild/'),
    ("Add ESLint config", ".eslintrc.json", '{"extends":"eslint:recommended","env":{"node":true,"es6":true}}'),
    ("Add Prettier config", ".prettierrc", '{"semi":true,"singleQuote":true,"tabWidth":2}'),
    ("Add README for React project", "projects/react-todo/README.md", '# React Todo App\\n\\nA simple todo application built with React.'),
    ("Add CSS for calculator", "projects/calculator/style.css", 'body{font-family:Arial;margin:0;padding:20px}.calculator{max-width:400px;margin:0 auto}'),
    ("Add HTML for calculator", "projects/calculator/index.html", '<!DOCTYPE html><html><head><title>Calculator</title></head><body><div id="calculator"></div></body></html>'),
    ("Create weather app structure", "projects/weather-app/index.html", '<!DOCTYPE html><html><head><title>Weather</title></head><body><div id="app"></div></body></html>'),
    ("Add weather app styles", "projects/weather-app/style.css", '.weather-card{padding:20px;border-radius:8px;background:#f0f0f0}'),
    ("Create config file", "config/database.js", 'module.exports={url:process.env.DB_URL||"mongodb://localhost:27017/myapp"}'),
]

for msg, filepath, content in simple_commits:
    create_commit(next_date(), msg, {filepath: content})
    commits_created += 1

# Generate remaining commits to reach 270
remaining = 270 - commits_created
print(f"\nAdding {remaining} more practice commits...")

practice_types = [
    ("Practice JavaScript algorithms", "javascript/algorithms/algo_{}.js", "// Algorithm practice\\nfunction solution() {{ return true; }}"),
    ("Add React component", "react/components/Component_{}.jsx", "import React from 'react';\\nfunction Component() {{ return <div>Component</div>; }}\\nexport default Component;"),
    ("Create API endpoint", "backend/routes/api_{}.js", "const express = require('express');\\nconst router = express.Router();\\nmodule.exports = router;"),
    ("Add utility function", "utils/helper_{}.js", "module.exports = {{ helper: () => {{ return true; }} }};"),
    ("Create CSS module", "styles/module_{}.css", ".container {{ padding: 20px; }}"),
    ("Add test file", "tests/test_{}.js", "test('sample test', () => {{ expect(true).toBe(true); }});"),
    ("Create database query", "database/queries/query_{}.js", "module.exports = {{ findAll: async () => {{ return []; }} }};"),
    ("Add configuration", "config/config_{}.js", "module.exports = {{ setting: 'value' }};"),
]

for i in range(remaining):
    commit_type = practice_types[i % len(practice_types)]
    msg, filepath_template, content = commit_type
    filepath = filepath_template.replace("{}", str(i))
    create_commit(next_date(), f"{msg} #{i+1}", {filepath: content})
    commits_created += 1

    if commits_created % 50 == 0:
        print(f"  Progress: {commits_created} commits created...")

print(f"\n{'='*60}")
print(f"✓ Successfully added {commits_created} new commits!")
print(f"{'='*60}\n")
print("Total commits in repository should now be ~300-350")
print("\nRun: git log --oneline | wc -l")
print("To verify total count")
