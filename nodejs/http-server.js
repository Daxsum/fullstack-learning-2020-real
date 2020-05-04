const http = require('http');

// Create a simple HTTP server
const server = http.createServer((req, res) => {
    // Set response header
    res.setHeader('Content-Type', 'text/html');

    // Handle different routes
    if (req.url === '/') {
        res.statusCode = 200;
        res.end('<h1>Welcome to Node.js Server!</h1><p>This is the home page.</p>');
    }
    else if (req.url === '/about') {
        res.statusCode = 200;
        res.end('<h1>About Page</h1><p>Learning Node.js HTTP module.</p>');
    }
    else if (req.url === '/api/data') {
        res.setHeader('Content-Type', 'application/json');
        res.statusCode = 200;
        const data = {
            message: 'Hello from API',
            timestamp: new Date().toISOString(),
            users: ['John', 'Jane', 'Bob']
        };
        res.end(JSON.stringify(data));
    }
    else {
        res.statusCode = 404;
        res.end('<h1>404 - Page Not Found</h1>');
    }
});

const PORT = 3000;
const HOST = 'localhost';

server.listen(PORT, HOST, () => {
    console.log(`Server running at http://${HOST}:${PORT}/`);
    console.log('Available routes:');
    console.log('  - http://localhost:3000/');
    console.log('  - http://localhost:3000/about');
    console.log('  - http://localhost:3000/api/data');
});