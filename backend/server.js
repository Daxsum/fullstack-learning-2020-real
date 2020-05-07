const express = require('express');
const app = express();

// Middleware
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Routes
app.get('/', (req, res) => {
    res.json({
        message: 'Welcome to Express API',
        version: '1.0.0',
        endpoints: ['/api/users', '/api/posts']
    });
});

app.get('/api/users', (req, res) => {
    const users = [
        { id: 1, name: 'John Doe', email: 'john@example.com', role: 'admin' },
        { id: 2, name: 'Jane Smith', email: 'jane@example.com', role: 'user' },
        { id: 3, name: 'Bob Johnson', email: 'bob@example.com', role: 'user' }
    ];
    res.json({ success: true, count: users.length, data: users });
});

app.get('/api/users/:id', (req, res) => {
    const userId = parseInt(req.params.id);
    const user = { id: userId, name: 'John Doe', email: 'john@example.com' };
    res.json({ success: true, data: user });
});

app.post('/api/users', (req, res) => {
    const newUser = req.body;
    res.status(201).json({
        success: true,
        message: 'User created successfully',
        data: { id: 4, ...newUser }
    });
});

app.get('/api/posts', (req, res) => {
    const posts = [
        { id: 1, title: 'Learning Node.js', author: 'John', likes: 42 },
        { id: 2, title: 'Express.js Tutorial', author: 'Jane', likes: 38 },
        { id: 3, title: 'Building REST APIs', author: 'Bob', likes: 55 }
    ];
    res.json({ success: true, count: posts.length, data: posts });
});

// 404 handler
app.use((req, res) => {
    res.status(404).json({ success: false, error: 'Route not found' });
});

// Error handler
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ success: false, error: 'Server error' });
});

const PORT = process.env.PORT || 5000;

app.listen(PORT, () => {
    console.log(`\n✓ Express server running on port ${PORT}`);
    console.log(`  http://localhost:${PORT}\n`);
});

module.exports = app;