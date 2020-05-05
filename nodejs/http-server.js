const http = require('http');
const url = require('url');

const server = http.createServer((req, res) => {
    const parsedUrl = url.parse(req.url, true);
    const pathname = parsedUrl.pathname;
    const method = req.method;

    console.log(`${method} ${pathname}`);

    // Set CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*');

    // Routes
    if (pathname === '/' && method === 'GET') {
        res.setHeader('Content-Type', 'text/html');
        res.statusCode = 200;
        res.end(`
            <!DOCTYPE html>
            <html>
            <head>
                <title>Node.js Server</title>
                <style>
                    body { font-family: Arial; max-width: 800px; margin: 50px auto; }
                    h1 { color: #4CAF50; }
                    a { display: block; margin: 10px 0; }
                </style>
            </head>
            <body>
                <h1>Welcome to My Node.js Server!</h1>
                <p>Server is running successfully.</p>
                <h2>Available Endpoints:</h2>
                <a href="/about">About Page</a>
                <a href="/api/users">API - Users</a>
                <a href="/api/stats">API - Stats</a>
            </body>
            </html>
        `);
    }
    else if (pathname === '/about' && method === 'GET') {
        res.setHeader('Content-Type', 'text/html');
        res.statusCode = 200;
        res.end('<h1>About</h1><p>This is a Node.js HTTP server created while learning backend development.</p>');
    }
    else if (pathname === '/api/users' && method === 'GET') {
        res.setHeader('Content-Type', 'application/json');
        res.statusCode = 200;
        const users = [
            { id: 1, name: 'John Doe', email: 'john@example.com' },
            { id: 2, name: 'Jane Smith', email: 'jane@example.com' },
            { id: 3, name: 'Bob Johnson', email: 'bob@example.com' }
        ];
        res.end(JSON.stringify({ success: true, data: users }));
    }
    else if (pathname === '/api/stats' && method === 'GET') {
        res.setHeader('Content-Type', 'application/json');
        res.statusCode = 200;
        const stats = {
            totalUsers: 150,
            activeUsers: 42,
            serverUptime: process.uptime(),
            timestamp: new Date().toISOString()
        };
        res.end(JSON.stringify({ success: true, data: stats }));
    }
    else {
        res.setHeader('Content-Type', 'application/json');
        res.statusCode = 404;
        res.end(JSON.stringify({ success: false, error: 'Route not found' }));
    }
});

const PORT = process.env.PORT || 3000;

server.listen(PORT, () => {
    console.log(`\n✓ Server running on http://localhost:${PORT}`);
    console.log(`\nPress Ctrl+C to stop\n`);
});