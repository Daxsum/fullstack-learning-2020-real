// Node.js Basics

// Built-in modules don't need installation
const os = require('os');
const path = require('path');

console.log('=== Node.js Basics ===\n');

// Operating System Info
console.log('Platform:', os.platform());
console.log('CPU Architecture:', os.arch());
console.log('CPU Cores:', os.cpus().length);
console.log('Total Memory:', Math.round(os.totalmem() / 1024 / 1024 / 1024), 'GB');
console.log('Free Memory:', Math.round(os.freemem() / 1024 / 1024 / 1024), 'GB');
console.log('Home Directory:', os.homedir());

// Path module
console.log('\n=== Path Module ===\n');
const filePath = '/users/john/documents/file.txt';

console.log('Directory name:', path.dirname(filePath));
console.log('Base name:', path.basename(filePath));
console.log('Extension:', path.extname(filePath));

// Join paths
const fullPath = path.join(__dirname, 'files', 'data.json');
console.log('Joined path:', fullPath);

// Process object
console.log('\n=== Process Info ===\n');
console.log('Node version:', process.version);
console.log('Current directory:', process.cwd());
console.log('Process ID:', process.pid);

// Environment variables
console.log('Environment:', process.env.NODE_ENV || 'development');

// Command line arguments
console.log('Arguments:', process.argv);

// Creating a simple module
function greet(name) {
    return `Hello, ${name}!`;
}

function add(a, b) {
    return a + b;
}

module.exports = {
    greet,
    add
};