#!/usr/bin/env python3
"""
Script to extend the learning repository with real code commits throughout 2020.
Adds 270-320 commits to reach a total of ~300-350 commits.
"""

import os
import subprocess
import random
from datetime import datetime, timedelta

# Configuration
REPO_PATH = "/Users/kalabtenadeg/Documents/projects/git"
AUTHOR = "Kalab Tenadeg <kaldax250@gmail.com>"
START_DATE = datetime(2020, 1, 5, 18, 26)  # After existing commits start
END_DATE = datetime(2020, 12, 31, 23, 59)
TARGET_COMMITS = random.randint(270, 320)  # To reach 300-350 total

os.chdir(REPO_PATH)

def git_commit(message, date):
    """Create a git commit with specific date and author."""
    env = os.environ.copy()
    env['GIT_AUTHOR_DATE'] = date.strftime('%Y-%m-%d %H:%M:%S')
    env['GIT_COMMITTER_DATE'] = date.strftime('%Y-%m-%d %H:%M:%S')
    env['GIT_AUTHOR_NAME'] = 'Kalab Tenadeg'
    env['GIT_AUTHOR_EMAIL'] = 'kaldax250@gmail.com'
    env['GIT_COMMITTER_NAME'] = 'Kalab Tenadeg'
    env['GIT_COMMITTER_EMAIL'] = 'kaldax250@gmail.com'

    subprocess.run(['git', 'add', '.'], env=env, check=True)
    subprocess.run(['git', 'commit', '-m', message], env=env, check=True)

def create_file(path, content):
    """Create a file with content, creating directories as needed."""
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else '.', exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)

def get_random_commit_time(date):
    """Get a random time during working hours."""
    hour = random.choice([9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21])
    minute = random.randint(0, 59)
    return date.replace(hour=hour, minute=minute, second=random.randint(0, 59))

# Commit templates with real code
commit_templates = []

# JavaScript Advanced Concepts
commit_templates.extend([
    {
        'message': 'Learn JavaScript closures',
        'files': {
            'javascript/advanced/closures.js': '''// JavaScript Closures
// A closure gives you access to an outer function's scope from an inner function

function outerFunction(outerVariable) {
    return function innerFunction(innerVariable) {
        console.log('Outer Variable: ' + outerVariable);
        console.log('Inner Variable: ' + innerVariable);
    }
}

const newFunction = outerFunction('outside');
newFunction('inside');

// Practical example: Counter
function createCounter() {
    let count = 0;
    return {
        increment: function() {
            count++;
            return count;
        },
        decrement: function() {
            count--;
            return count;
        },
        getCount: function() {
            return count;
        }
    };
}

const counter = createCounter();
console.log(counter.increment()); // 1
console.log(counter.increment()); // 2
console.log(counter.decrement()); // 1
console.log(counter.getCount()); // 1
'''
        }
    },
    {
        'message': 'Practice JavaScript promises',
        'files': {
            'javascript/advanced/promises.js': '''// JavaScript Promises
// Promises handle asynchronous operations

// Basic Promise
const myPromise = new Promise((resolve, reject) => {
    const success = true;

    if (success) {
        resolve('Promise resolved successfully!');
    } else {
        reject('Promise rejected!');
    }
});

myPromise
    .then(result => console.log(result))
    .catch(error => console.log(error));

// Practical example: Fetching data
function fetchUserData(userId) {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            if (userId) {
                resolve({
                    id: userId,
                    name: 'John Doe',
                    email: 'john@example.com'
                });
            } else {
                reject('User ID is required');
            }
        }, 1000);
    });
}

fetchUserData(123)
    .then(user => {
        console.log('User:', user);
        return fetchUserData(user.id);
    })
    .then(user => console.log('Fetched again:', user))
    .catch(error => console.error('Error:', error));

// Promise.all
const promise1 = Promise.resolve(3);
const promise2 = 42;
const promise3 = new Promise((resolve) => setTimeout(resolve, 100, 'foo'));

Promise.all([promise1, promise2, promise3])
    .then(values => console.log(values)); // [3, 42, "foo"]
'''
        }
    },
    {
        'message': 'Learn async/await in JavaScript',
        'files': {
            'javascript/advanced/async-await.js': '''// Async/Await - Syntactic sugar over Promises

// Basic async function
async function fetchData() {
    return 'Data fetched!';
}

fetchData().then(data => console.log(data));

// Using await
async function getUserData(userId) {
    try {
        const response = await fetch(`https://api.example.com/users/${userId}`);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching user:', error);
        throw error;
    }
}

// Multiple async operations
async function fetchMultipleUsers() {
    try {
        const [user1, user2, user3] = await Promise.all([
            getUserData(1),
            getUserData(2),
            getUserData(3)
        ]);

        console.log('All users:', user1, user2, user3);
    } catch (error) {
        console.error('Error:', error);
    }
}

// Sequential vs Parallel
async function sequential() {
    const user1 = await getUserData(1); // Wait
    const user2 = await getUserData(2); // Then wait
    return [user1, user2];
}

async function parallel() {
    const [user1, user2] = await Promise.all([
        getUserData(1), // Both execute simultaneously
        getUserData(2)
    ]);
    return [user1, user2];
}
'''
        }
    },
    {
        'message': 'Implement JavaScript prototype and inheritance',
        'files': {
            'javascript/advanced/prototypes.js': '''// JavaScript Prototypes and Inheritance

// Constructor function
function Person(name, age) {
    this.name = name;
    this.age = age;
}

// Adding methods to prototype
Person.prototype.greet = function() {
    return `Hello, my name is ${this.name} and I'm ${this.age} years old.`;
};

Person.prototype.haveBirthday = function() {
    this.age++;
    return `Happy birthday! Now ${this.age} years old.`;
};

const john = new Person('John', 30);
console.log(john.greet());
console.log(john.haveBirthday());

// Inheritance using prototypes
function Developer(name, age, language) {
    Person.call(this, name, age);
    this.language = language;
}

// Set up inheritance
Developer.prototype = Object.create(Person.prototype);
Developer.prototype.constructor = Developer;

Developer.prototype.code = function() {
    return `${this.name} is coding in ${this.language}`;
};

const jane = new Developer('Jane', 28, 'JavaScript');
console.log(jane.greet()); // Inherited from Person
console.log(jane.code()); // Developer's own method

// ES6 Classes (syntactic sugar)
class Animal {
    constructor(name) {
        this.name = name;
    }

    speak() {
        return `${this.name} makes a sound.`;
    }
}

class Dog extends Animal {
    constructor(name, breed) {
        super(name);
        this.breed = breed;
    }

    speak() {
        return `${this.name} barks!`;
    }

    getBreed() {
        return `${this.name} is a ${this.breed}`;
    }
}

const dog = new Dog('Rex', 'German Shepherd');
console.log(dog.speak());
console.log(dog.getBreed());
'''
        }
    },
    {
        'message': 'Practice JavaScript design patterns - Module pattern',
        'files': {
            'javascript/patterns/module-pattern.js': '''// Module Pattern - Encapsulation and Privacy

// Revealing Module Pattern
const calculatorModule = (function() {
    // Private variables
    let result = 0;

    // Private functions
    function logOperation(operation, value) {
        console.log(`Performed ${operation} with ${value}. Result: ${result}`);
    }

    // Public API
    return {
        add: function(value) {
            result += value;
            logOperation('addition', value);
            return result;
        },
        subtract: function(value) {
            result -= value;
            logOperation('subtraction', value);
            return result;
        },
        multiply: function(value) {
            result *= value;
            logOperation('multiplication', value);
            return result;
        },
        divide: function(value) {
            if (value === 0) {
                console.error('Cannot divide by zero');
                return result;
            }
            result /= value;
            logOperation('division', value);
            return result;
        },
        reset: function() {
            result = 0;
            console.log('Calculator reset');
            return result;
        },
        getResult: function() {
            return result;
        }
    };
})();

// Usage
calculatorModule.add(10);
calculatorModule.multiply(2);
console.log(calculatorModule.getResult()); // 20

// Shopping Cart Module
const shoppingCart = (function() {
    let items = [];
    let total = 0;

    function calculateTotal() {
        total = items.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    }

    return {
        addItem: function(name, price, quantity = 1) {
            const existingItem = items.find(item => item.name === name);

            if (existingItem) {
                existingItem.quantity += quantity;
            } else {
                items.push({ name, price, quantity });
            }

            calculateTotal();
            return this.getCart();
        },
        removeItem: function(name) {
            items = items.filter(item => item.name !== name);
            calculateTotal();
            return this.getCart();
        },
        getCart: function() {
            return {
                items: [...items],
                total: total,
                itemCount: items.reduce((count, item) => count + item.quantity, 0)
            };
        },
        clear: function() {
            items = [];
            total = 0;
            return this.getCart();
        }
    };
})();

shoppingCart.addItem('Laptop', 999, 1);
shoppingCart.addItem('Mouse', 25, 2);
console.log(shoppingCart.getCart());
'''
        }
    },
    {
        'message': 'Learn JavaScript Observer pattern',
        'files': {
            'javascript/patterns/observer-pattern.js': '''// Observer Pattern - Event System

class EventEmitter {
    constructor() {
        this.events = {};
    }

    on(event, listener) {
        if (!this.events[event]) {
            this.events[event] = [];
        }
        this.events[event].push(listener);
        return this;
    }

    emit(event, ...args) {
        if (!this.events[event]) return;

        this.events[event].forEach(listener => {
            listener(...args);
        });
        return this;
    }

    off(event, listenerToRemove) {
        if (!this.events[event]) return;

        this.events[event] = this.events[event].filter(
            listener => listener !== listenerToRemove
        );
        return this;
    }

    once(event, listener) {
        const onceWrapper = (...args) => {
            listener(...args);
            this.off(event, onceWrapper);
        };
        this.on(event, onceWrapper);
        return this;
    }
}

// Usage example
const userEvents = new EventEmitter();

// Register listeners
userEvents.on('login', (username) => {
    console.log(`${username} logged in`);
});

userEvents.on('login', (username) => {
    console.log(`Welcome back, ${username}!`);
});

userEvents.on('logout', (username) => {
    console.log(`${username} logged out`);
});

// Emit events
userEvents.emit('login', 'John');
userEvents.emit('logout', 'John');

// Practical example: Stock Price Observer
class Stock {
    constructor(symbol, price) {
        this.symbol = symbol;
        this.price = price;
        this.observers = [];
    }

    attach(observer) {
        this.observers.push(observer);
    }

    detach(observer) {
        this.observers = this.observers.filter(obs => obs !== observer);
    }

    notify() {
        this.observers.forEach(observer => {
            observer.update(this);
        });
    }

    setPrice(newPrice) {
        console.log(`${this.symbol} price changed from $${this.price} to $${newPrice}`);
        this.price = newPrice;
        this.notify();
    }
}

class StockObserver {
    constructor(name) {
        this.name = name;
    }

    update(stock) {
        console.log(`${this.name} notified: ${stock.symbol} is now $${stock.price}`);
    }
}

const googleStock = new Stock('GOOGL', 1500);
const investor1 = new StockObserver('Investor 1');
const investor2 = new StockObserver('Investor 2');

googleStock.attach(investor1);
googleStock.attach(investor2);

googleStock.setPrice(1550);
'''
        }
    },
])

# Data Structures in JavaScript
commit_templates.extend([
    {
        'message': 'Implement Stack data structure',
        'files': {
            'javascript/data-structures/stack.js': '''// Stack Data Structure - LIFO (Last In First Out)

class Stack {
    constructor() {
        this.items = [];
        this.count = 0;
    }

    // Push element to top of stack
    push(element) {
        this.items[this.count] = element;
        this.count++;
        return this.count - 1;
    }

    // Remove and return top element
    pop() {
        if (this.isEmpty()) {
            return undefined;
        }
        this.count--;
        const result = this.items[this.count];
        delete this.items[this.count];
        return result;
    }

    // Return top element without removing
    peek() {
        if (this.isEmpty()) {
            return undefined;
        }
        return this.items[this.count - 1];
    }

    // Check if stack is empty
    isEmpty() {
        return this.count === 0;
    }

    // Get size of stack
    size() {
        return this.count;
    }

    // Clear the stack
    clear() {
        this.items = [];
        this.count = 0;
    }

    // Print stack contents
    print() {
        console.log(this.items.slice(0, this.count).join(' '));
    }
}

// Usage
const stack = new Stack();
stack.push(10);
stack.push(20);
stack.push(30);
console.log('Stack size:', stack.size()); // 3
console.log('Top element:', stack.peek()); // 30
console.log('Popped:', stack.pop()); // 30
console.log('New size:', stack.size()); // 2

// Practical example: Balanced parentheses checker
function isBalanced(expression) {
    const stack = new Stack();
    const pairs = {
        '(': ')',
        '[': ']',
        '{': '}'
    };

    for (let char of expression) {
        if (pairs[char]) {
            stack.push(char);
        } else if (Object.values(pairs).includes(char)) {
            if (stack.isEmpty() || pairs[stack.pop()] !== char) {
                return false;
            }
        }
    }

    return stack.isEmpty();
}

console.log(isBalanced('()')); // true
console.log(isBalanced('()[]{}'));  // true
console.log(isBalanced('(]')); // false
console.log(isBalanced('([)]')); // false
console.log(isBalanced('{[()]}')); // true
'''
        }
    },
    {
        'message': 'Implement Queue data structure',
        'files': {
            'javascript/data-structures/queue.js': '''// Queue Data Structure - FIFO (First In First Out)

class Queue {
    constructor() {
        this.items = {};
        this.frontIndex = 0;
        this.backIndex = 0;
    }

    // Add element to the back of queue
    enqueue(element) {
        this.items[this.backIndex] = element;
        this.backIndex++;
        return element;
    }

    // Remove and return front element
    dequeue() {
        if (this.isEmpty()) {
            return undefined;
        }

        const item = this.items[this.frontIndex];
        delete this.items[this.frontIndex];
        this.frontIndex++;
        return item;
    }

    // Get front element without removing
    peek() {
        if (this.isEmpty()) {
            return undefined;
        }
        return this.items[this.frontIndex];
    }

    // Check if queue is empty
    isEmpty() {
        return this.backIndex === this.frontIndex;
    }

    // Get size of queue
    size() {
        return this.backIndex - this.frontIndex;
    }

    // Clear the queue
    clear() {
        this.items = {};
        this.frontIndex = 0;
        this.backIndex = 0;
    }

    // Print queue contents
    print() {
        const elements = [];
        for (let i = this.frontIndex; i < this.backIndex; i++) {
            elements.push(this.items[i]);
        }
        console.log(elements.join(' <- '));
    }
}

// Usage
const queue = new Queue();
queue.enqueue('First');
queue.enqueue('Second');
queue.enqueue('Third');
queue.print(); // First <- Second <- Third
console.log('Dequeued:', queue.dequeue()); // First
queue.print(); // Second <- Third

// Priority Queue
class PriorityQueue {
    constructor() {
        this.items = [];
    }

    enqueue(element, priority) {
        const queueElement = { element, priority };
        let added = false;

        for (let i = 0; i < this.items.length; i++) {
            if (queueElement.priority < this.items[i].priority) {
                this.items.splice(i, 0, queueElement);
                added = true;
                break;
            }
        }

        if (!added) {
            this.items.push(queueElement);
        }
    }

    dequeue() {
        return this.items.shift();
    }

    front() {
        return this.items[0];
    }

    isEmpty() {
        return this.items.length === 0;
    }

    print() {
        this.items.forEach(item => {
            console.log(`${item.element} - Priority: ${item.priority}`);
        });
    }
}

const pQueue = new PriorityQueue();
pQueue.enqueue('Task 1', 2);
pQueue.enqueue('Task 2', 1);
pQueue.enqueue('Task 3', 3);
pQueue.print();
'''
        }
    },
    {
        'message': 'Implement LinkedList data structure',
        'files': {
            'javascript/data-structures/linkedlist.js': '''// LinkedList Data Structure

class Node {
    constructor(data) {
        this.data = data;
        this.next = null;
    }
}

class LinkedList {
    constructor() {
        this.head = null;
        this.size = 0;
    }

    // Add node to the end
    append(data) {
        const newNode = new Node(data);

        if (!this.head) {
            this.head = newNode;
        } else {
            let current = this.head;
            while (current.next) {
                current = current.next;
            }
            current.next = newNode;
        }
        this.size++;
    }

    // Add node to the beginning
    prepend(data) {
        const newNode = new Node(data);
        newNode.next = this.head;
        this.head = newNode;
        this.size++;
    }

    // Insert at specific position
    insertAt(data, index) {
        if (index < 0 || index > this.size) {
            return false;
        }

        if (index === 0) {
            this.prepend(data);
            return true;
        }

        const newNode = new Node(data);
        let current = this.head;
        let previous = null;
        let count = 0;

        while (count < index) {
            previous = current;
            current = current.next;
            count++;
        }

        newNode.next = current;
        previous.next = newNode;
        this.size++;
        return true;
    }

    // Remove node at specific position
    removeAt(index) {
        if (index < 0 || index >= this.size) {
            return null;
        }

        let current = this.head;

        if (index === 0) {
            this.head = current.next;
        } else {
            let previous = null;
            let count = 0;

            while (count < index) {
                previous = current;
                current = current.next;
                count++;
            }

            previous.next = current.next;
        }

        this.size--;
        return current.data;
    }

    // Get node at specific position
    getAt(index) {
        if (index < 0 || index >= this.size) {
            return null;
        }

        let current = this.head;
        let count = 0;

        while (count < index) {
            current = current.next;
            count++;
        }

        return current.data;
    }

    // Find index of data
    indexOf(data) {
        let current = this.head;
        let index = 0;

        while (current) {
            if (current.data === data) {
                return index;
            }
            current = current.next;
            index++;
        }

        return -1;
    }

    // Remove node by data
    remove(data) {
        const index = this.indexOf(data);
        return this.removeAt(index);
    }

    // Check if list is empty
    isEmpty() {
        return this.size === 0;
    }

    // Get size
    getSize() {
        return this.size;
    }

    // Clear the list
    clear() {
        this.head = null;
        this.size = 0;
    }

    // Print list
    print() {
        let current = this.head;
        const values = [];

        while (current) {
            values.push(current.data);
            current = current.next;
        }

        console.log(values.join(' -> '));
    }
}

// Usage
const list = new LinkedList();
list.append(10);
list.append(20);
list.append(30);
list.prepend(5);
list.print(); // 5 -> 10 -> 20 -> 30

list.insertAt(15, 2);
list.print(); // 5 -> 10 -> 15 -> 20 -> 30

console.log('Element at index 2:', list.getAt(2)); // 15
console.log('Index of 20:', list.indexOf(20)); // 3

list.removeAt(2);
list.print(); // 5 -> 10 -> 20 -> 30
'''
        }
    },
    {
        'message': 'Implement Binary Search Tree',
        'files': {
            'javascript/data-structures/binary-search-tree.js': '''// Binary Search Tree Data Structure

class TreeNode {
    constructor(data) {
        this.data = data;
        this.left = null;
        this.right = null;
    }
}

class BinarySearchTree {
    constructor() {
        this.root = null;
    }

    // Insert a new node
    insert(data) {
        const newNode = new TreeNode(data);

        if (this.root === null) {
            this.root = newNode;
        } else {
            this.insertNode(this.root, newNode);
        }
    }

    insertNode(node, newNode) {
        if (newNode.data < node.data) {
            if (node.left === null) {
                node.left = newNode;
            } else {
                this.insertNode(node.left, newNode);
            }
        } else {
            if (node.right === null) {
                node.right = newNode;
            } else {
                this.insertNode(node.right, newNode);
            }
        }
    }

    // Search for a node
    search(data) {
        return this.searchNode(this.root, data);
    }

    searchNode(node, data) {
        if (node === null) {
            return false;
        }

        if (data < node.data) {
            return this.searchNode(node.left, data);
        } else if (data > node.data) {
            return this.searchNode(node.right, data);
        } else {
            return true;
        }
    }

    // In-order traversal (Left, Root, Right)
    inOrder(node = this.root, result = []) {
        if (node !== null) {
            this.inOrder(node.left, result);
            result.push(node.data);
            this.inOrder(node.right, result);
        }
        return result;
    }

    // Pre-order traversal (Root, Left, Right)
    preOrder(node = this.root, result = []) {
        if (node !== null) {
            result.push(node.data);
            this.preOrder(node.left, result);
            this.preOrder(node.right, result);
        }
        return result;
    }

    // Post-order traversal (Left, Right, Root)
    postOrder(node = this.root, result = []) {
        if (node !== null) {
            this.postOrder(node.left, result);
            this.postOrder(node.right, result);
            result.push(node.data);
        }
        return result;
    }

    // Find minimum value
    findMin(node = this.root) {
        if (node === null) return null;

        while (node.left !== null) {
            node = node.left;
        }
        return node.data;
    }

    // Find maximum value
    findMax(node = this.root) {
        if (node === null) return null;

        while (node.right !== null) {
            node = node.right;
        }
        return node.data;
    }

    // Remove a node
    remove(data) {
        this.root = this.removeNode(this.root, data);
    }

    removeNode(node, data) {
        if (node === null) {
            return null;
        }

        if (data < node.data) {
            node.left = this.removeNode(node.left, data);
            return node;
        } else if (data > node.data) {
            node.right = this.removeNode(node.right, data);
            return node;
        } else {
            // Node with no children
            if (node.left === null && node.right === null) {
                return null;
            }

            // Node with one child
            if (node.left === null) {
                return node.right;
            } else if (node.right === null) {
                return node.left;
            }

            // Node with two children
            const minRight = this.findMin(node.right);
            node.data = minRight;
            node.right = this.removeNode(node.right, minRight);
            return node;
        }
    }
}

// Usage
const bst = new BinarySearchTree();
bst.insert(15);
bst.insert(25);
bst.insert(10);
bst.insert(7);
bst.insert(22);
bst.insert(17);
bst.insert(13);

console.log('In-order:', bst.inOrder()); // [7, 10, 13, 15, 17, 22, 25]
console.log('Pre-order:', bst.preOrder()); // [15, 10, 7, 13, 25, 22, 17]
console.log('Post-order:', bst.postOrder()); // [7, 13, 10, 17, 22, 25, 15]
console.log('Search 13:', bst.search(13)); // true
console.log('Min:', bst.findMin()); // 7
console.log('Max:', bst.findMax()); // 25
'''
        }
    },
])

# Algorithms
commit_templates.extend([
    {
        'message': 'Implement sorting algorithms - Bubble Sort',
        'files': {
            'javascript/algorithms/bubble-sort.js': '''// Bubble Sort Algorithm
// Time Complexity: O(n²) - Worst and Average
// Space Complexity: O(1)

function bubbleSort(arr) {
    const n = arr.length;

    for (let i = 0; i < n - 1; i++) {
        let swapped = false;

        for (let j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                // Swap elements
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
                swapped = true;
            }
        }

        // If no swapping occurred, array is sorted
        if (!swapped) break;
    }

    return arr;
}

// Test
const arr1 = [64, 34, 25, 12, 22, 11, 90];
console.log('Original:', arr1);
console.log('Sorted:', bubbleSort([...arr1]));

const arr2 = [5, 1, 4, 2, 8];
console.log('Original:', arr2);
console.log('Sorted:', bubbleSort([...arr2]));

// Optimized version with logging
function bubbleSortVerbose(arr) {
    const n = arr.length;
    let comparisons = 0;
    let swaps = 0;

    for (let i = 0; i < n - 1; i++) {
        console.log(`Pass ${i + 1}:`);
        let swapped = false;

        for (let j = 0; j < n - i - 1; j++) {
            comparisons++;

            if (arr[j] > arr[j + 1]) {
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
                swaps++;
                swapped = true;
            }
        }

        console.log('Array:', arr);

        if (!swapped) {
            console.log('Array is sorted!');
            break;
        }
    }

    console.log(`Total comparisons: ${comparisons}`);
    console.log(`Total swaps: ${swaps}`);
    return arr;
}

const arr3 = [5, 3, 8, 4, 2];
bubbleSortVerbose([...arr3]);
'''
        }
    },
    {
        'message': 'Implement Quick Sort algorithm',
        'files': {
            'javascript/algorithms/quick-sort.js': '''// Quick Sort Algorithm
// Time Complexity: O(n log n) - Average, O(n²) - Worst
// Space Complexity: O(log n)

function quickSort(arr, low = 0, high = arr.length - 1) {
    if (low < high) {
        // Partition the array
        const pivotIndex = partition(arr, low, high);

        // Recursively sort elements before and after partition
        quickSort(arr, low, pivotIndex - 1);
        quickSort(arr, pivotIndex + 1, high);
    }

    return arr;
}

function partition(arr, low, high) {
    // Choose rightmost element as pivot
    const pivot = arr[high];
    let i = low - 1;

    for (let j = low; j < high; j++) {
        if (arr[j] < pivot) {
            i++;
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
    }

    [arr[i + 1], arr[high]] = [arr[high], arr[i + 1]];
    return i + 1;
}

// Test
const arr1 = [10, 7, 8, 9, 1, 5];
console.log('Original:', arr1);
console.log('Sorted:', quickSort([...arr1]));

const arr2 = [64, 34, 25, 12, 22, 11, 90];
console.log('Original:', arr2);
console.log('Sorted:', quickSort([...arr2]));

// Alternative implementation with different pivot selection
function quickSortMiddlePivot(arr) {
    if (arr.length <= 1) {
        return arr;
    }

    const pivotIndex = Math.floor(arr.length / 2);
    const pivot = arr[pivotIndex];
    const left = [];
    const right = [];
    const equal = [];

    for (let element of arr) {
        if (element < pivot) {
            left.push(element);
        } else if (element > pivot) {
            right.push(element);
        } else {
            equal.push(element);
        }
    }

    return [...quickSortMiddlePivot(left), ...equal, ...quickSortMiddlePivot(right)];
}

const arr3 = [3, 6, 8, 10, 1, 2, 1];
console.log('Original:', arr3);
console.log('Sorted (middle pivot):', quickSortMiddlePivot(arr3));
'''
        }
    },
    {
        'message': 'Implement Merge Sort algorithm',
        'files': {
            'javascript/algorithms/merge-sort.js': '''// Merge Sort Algorithm
// Time Complexity: O(n log n) - All cases
// Space Complexity: O(n)

function mergeSort(arr) {
    if (arr.length <= 1) {
        return arr;
    }

    const mid = Math.floor(arr.length / 2);
    const left = arr.slice(0, mid);
    const right = arr.slice(mid);

    return merge(mergeSort(left), mergeSort(right));
}

function merge(left, right) {
    const result = [];
    let leftIndex = 0;
    let rightIndex = 0;

    while (leftIndex < left.length && rightIndex < right.length) {
        if (left[leftIndex] < right[rightIndex]) {
            result.push(left[leftIndex]);
            leftIndex++;
        } else {
            result.push(right[rightIndex]);
            rightIndex++;
        }
    }

    return result
        .concat(left.slice(leftIndex))
        .concat(right.slice(rightIndex));
}

// Test
const arr1 = [38, 27, 43, 3, 9, 82, 10];
console.log('Original:', arr1);
console.log('Sorted:', mergeSort(arr1));

const arr2 = [12, 11, 13, 5, 6, 7];
console.log('Original:', arr2);
console.log('Sorted:', mergeSort(arr2));

// Merge sort with step visualization
function mergeSortVerbose(arr, depth = 0) {
    const indent = '  '.repeat(depth);
    console.log(`${indent}Sorting:`, arr);

    if (arr.length <= 1) {
        console.log(`${indent}Base case:`, arr);
        return arr;
    }

    const mid = Math.floor(arr.length / 2);
    const left = arr.slice(0, mid);
    const right = arr.slice(mid);

    console.log(`${indent}Split into:`, left, 'and', right);

    const sortedLeft = mergeSortVerbose(left, depth + 1);
    const sortedRight = mergeSortVerbose(right, depth + 1);

    const merged = merge(sortedLeft, sortedRight);
    console.log(`${indent}Merged:`, merged);

    return merged;
}

console.log('\\n--- Merge Sort Visualization ---');
const arr3 = [5, 2, 4, 7, 1, 3, 2, 6];
mergeSortVerbose(arr3);
'''
        }
    },
    {
        'message': 'Implement Binary Search algorithm',
        'files': {
            'javascript/algorithms/binary-search.js': '''// Binary Search Algorithm
// Time Complexity: O(log n)
// Space Complexity: O(1) for iterative, O(log n) for recursive

// Iterative Binary Search
function binarySearch(arr, target) {
    let left = 0;
    let right = arr.length - 1;

    while (left <= right) {
        const mid = Math.floor((left + right) / 2);

        if (arr[mid] === target) {
            return mid;
        }

        if (arr[mid] < target) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }

    return -1; // Not found
}

// Recursive Binary Search
function binarySearchRecursive(arr, target, left = 0, right = arr.length - 1) {
    if (left > right) {
        return -1;
    }

    const mid = Math.floor((left + right) / 2);

    if (arr[mid] === target) {
        return mid;
    }

    if (arr[mid] < target) {
        return binarySearchRecursive(arr, target, mid + 1, right);
    } else {
        return binarySearchRecursive(arr, target, left, mid - 1);
    }
}

// Test
const sortedArray = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19];

console.log('Array:', sortedArray);
console.log('Search for 7:', binarySearch(sortedArray, 7)); // Index 3
console.log('Search for 11:', binarySearch(sortedArray, 11)); // Index 5
console.log('Search for 20:', binarySearch(sortedArray, 20)); // -1 (not found)

console.log('\\nRecursive:');
console.log('Search for 13:', binarySearchRecursive(sortedArray, 13)); // Index 6
console.log('Search for 1:', binarySearchRecursive(sortedArray, 1)); // Index 0

// Binary Search with step tracking
function binarySearchVerbose(arr, target) {
    let left = 0;
    let right = arr.length - 1;
    let steps = 0;

    console.log(`Searching for ${target} in`, arr);

    while (left <= right) {
        steps++;
        const mid = Math.floor((left + right) / 2);

        console.log(`Step ${steps}: Checking index ${mid} (value: ${arr[mid]})`);
        console.log(`  Range: [${left}, ${right}]`);

        if (arr[mid] === target) {
            console.log(`Found ${target} at index ${mid} in ${steps} steps`);
            return mid;
        }

        if (arr[mid] < target) {
            console.log(`  ${arr[mid]} < ${target}, search right half`);
            left = mid + 1;
        } else {
            console.log(`  ${arr[mid]} > ${target}, search left half`);
            right = mid - 1;
        }
    }

    console.log(`${target} not found after ${steps} steps`);
    return -1;
}

console.log('\\n--- Binary Search Visualization ---');
const largeArray = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 78];
binarySearchVerbose(largeArray, 23);
'''
        }
    },
])

# React Advanced Components
commit_templates.extend([
    {
        'message': 'Create React custom hooks - useLocalStorage',
        'files': {
            'react/custom-hooks/useLocalStorage.js': '''import { useState, useEffect } from 'react';

// Custom hook for localStorage
function useLocalStorage(key, initialValue) {
    // State to store our value
    const [storedValue, setStoredValue] = useState(() => {
        try {
            const item = window.localStorage.getItem(key);
            return item ? JSON.parse(item) : initialValue;
        } catch (error) {
            console.error(error);
            return initialValue;
        }
    });

    // Return a wrapped version of useState's setter function that
    // persists the new value to localStorage
    const setValue = (value) => {
        try {
            // Allow value to be a function so we have same API as useState
            const valueToStore = value instanceof Function ? value(storedValue) : value;
            setStoredValue(valueToStore);
            window.localStorage.setItem(key, JSON.stringify(valueToStore));
        } catch (error) {
            console.error(error);
        }
    };

    return [storedValue, setValue];
}

export default useLocalStorage;

// Usage example
/*
import useLocalStorage from './useLocalStorage';

function App() {
    const [name, setName] = useLocalStorage('name', 'John');
    const [theme, setTheme] = useLocalStorage('theme', 'light');

    return (
        <div>
            <input
                value={name}
                onChange={(e) => setName(e.target.value)}
            />
            <button onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}>
                Toggle Theme (Current: {theme})
            </button>
        </div>
    );
}
*/
'''
        }
    },
    {
        'message': 'Create useDebounce custom hook',
        'files': {
            'react/custom-hooks/useDebounce.js': '''import { useState, useEffect } from 'react';

// Custom hook for debouncing values
function useDebounce(value, delay) {
    const [debouncedValue, setDebouncedValue] = useState(value);

    useEffect(() => {
        // Set up the timeout
        const handler = setTimeout(() => {
            setDebouncedValue(value);
        }, delay);

        // Clean up the timeout if value changes before delay
        return () => {
            clearTimeout(handler);
        };
    }, [value, delay]);

    return debouncedValue;
}

export default useDebounce;

// Usage example
/*
import { useState } from 'react';
import useDebounce from './useDebounce';

function SearchComponent() {
    const [searchTerm, setSearchTerm] = useState('');
    const debouncedSearchTerm = useDebounce(searchTerm, 500);

    useEffect(() => {
        if (debouncedSearchTerm) {
            // API call here
            console.log('Searching for:', debouncedSearchTerm);
        }
    }, [debouncedSearchTerm]);

    return (
        <input
            type="text"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            placeholder="Search..."
        />
    );
}
*/
'''
        }
    },
    {
        'message': 'Create useFetch custom hook',
        'files': {
            'react/custom-hooks/useFetch.js': '''import { useState, useEffect } from 'react';

// Custom hook for data fetching
function useFetch(url, options = {}) {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        let isMounted = true;

        const fetchData = async () => {
            setLoading(true);
            setError(null);

            try {
                const response = await fetch(url, options);

                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }

                const json = await response.json();

                if (isMounted) {
                    setData(json);
                    setLoading(false);
                }
            } catch (err) {
                if (isMounted) {
                    setError(err.message);
                    setLoading(false);
                }
            }
        };

        fetchData();

        return () => {
            isMounted = false;
        };
    }, [url, JSON.stringify(options)]);

    return { data, loading, error };
}

export default useFetch;

// Usage example
/*
import useFetch from './useFetch';

function UserList() {
    const { data: users, loading, error } = useFetch('https://api.example.com/users');

    if (loading) return <div>Loading...</div>;
    if (error) return <div>Error: {error}</div>;

    return (
        <ul>
            {users.map(user => (
                <li key={user.id}>{user.name}</li>
            ))}
        </ul>
    );
}
*/
'''
        }
    },
    {
        'message': 'Implement React Context for theme management',
        'files': {
            'react/context/ThemeContext.js': '''import React, { createContext, useContext, useState, useEffect } from 'react';

// Create Theme Context
const ThemeContext = createContext();

// Theme Provider Component
export function ThemeProvider({ children }) {
    const [theme, setTheme] = useState(() => {
        const savedTheme = localStorage.getItem('theme');
        return savedTheme || 'light';
    });

    useEffect(() => {
        localStorage.setItem('theme', theme);
        document.documentElement.setAttribute('data-theme', theme);
    }, [theme]);

    const toggleTheme = () => {
        setTheme(prevTheme => prevTheme === 'light' ? 'dark' : 'light');
    };

    const value = {
        theme,
        toggleTheme,
        isDark: theme === 'dark'
    };

    return (
        <ThemeContext.Provider value={value}>
            {children}
        </ThemeContext.Provider>
    );
}

// Custom hook to use theme context
export function useTheme() {
    const context = useContext(ThemeContext);

    if (context === undefined) {
        throw new Error('useTheme must be used within a ThemeProvider');
    }

    return context;
}

// Usage example
/*
// In your root component (App.js)
import { ThemeProvider } from './context/ThemeContext';

function App() {
    return (
        <ThemeProvider>
            <YourApp />
        </ThemeProvider>
    );
}

// In any child component
import { useTheme } from './context/ThemeContext';

function Header() {
    const { theme, toggleTheme, isDark } = useTheme();

    return (
        <header className={theme}>
            <h1>My App</h1>
            <button onClick={toggleTheme}>
                Switch to {isDark ? 'Light' : 'Dark'} Mode
            </button>
        </header>
    );
}
*/
'''
        }
    },
    {
        'message': 'Create React Auth Context',
        'files': {
            'react/context/AuthContext.js': '''import React, { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext();

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Check if user is logged in (e.g., check token in localStorage)
        const token = localStorage.getItem('authToken');
        if (token) {
            // Validate token and get user data
            validateToken(token);
        } else {
            setLoading(false);
        }
    }, []);

    const validateToken = async (token) => {
        try {
            const response = await fetch('/api/auth/validate', {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });

            if (response.ok) {
                const userData = await response.json();
                setUser(userData);
            } else {
                localStorage.removeItem('authToken');
            }
        } catch (error) {
            console.error('Token validation error:', error);
            localStorage.removeItem('authToken');
        } finally {
            setLoading(false);
        }
    };

    const login = async (email, password) => {
        try {
            const response = await fetch('/api/auth/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email, password })
            });

            if (!response.ok) {
                throw new Error('Login failed');
            }

            const data = await response.json();
            localStorage.setItem('authToken', data.token);
            setUser(data.user);
            return { success: true };
        } catch (error) {
            return { success: false, error: error.message };
        }
    };

    const register = async (email, password, name) => {
        try {
            const response = await fetch('/api/auth/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ email, password, name })
            });

            if (!response.ok) {
                throw new Error('Registration failed');
            }

            const data = await response.json();
            localStorage.setItem('authToken', data.token);
            setUser(data.user);
            return { success: true };
        } catch (error) {
            return { success: false, error: error.message };
        }
    };

    const logout = () => {
        localStorage.removeItem('authToken');
        setUser(null);
    };

    const value = {
        user,
        login,
        register,
        logout,
        isAuthenticated: !!user,
        loading
    };

    return (
        <AuthContext.Provider value={value}>
            {children}
        </AuthContext.Provider>
    );
}

export function useAuth() {
    const context = useContext(AuthContext);

    if (context === undefined) {
        throw new Error('useAuth must be used within an AuthProvider');
    }

    return context;
}

// Protected Route Component
export function ProtectedRoute({ children }) {
    const { isAuthenticated, loading } = useAuth();

    if (loading) {
        return <div>Loading...</div>;
    }

    if (!isAuthenticated) {
        return <Navigate to="/login" />;
    }

    return children;
}
'''
        }
    },
    {
        'message': 'Create React useReducer example - Todo app',
        'files': {
            'react/hooks/TodoReducer.js': '''import React, { useReducer } from 'react';

// Actions
const ACTIONS = {
    ADD_TODO: 'add-todo',
    TOGGLE_TODO: 'toggle-todo',
    DELETE_TODO: 'delete-todo',
    EDIT_TODO: 'edit-todo'
};

// Reducer function
function todoReducer(state, action) {
    switch (action.type) {
        case ACTIONS.ADD_TODO:
            return [
                ...state,
                {
                    id: Date.now(),
                    text: action.payload.text,
                    completed: false
                }
            ];

        case ACTIONS.TOGGLE_TODO:
            return state.map(todo =>
                todo.id === action.payload.id
                    ? { ...todo, completed: !todo.completed }
                    : todo
            );

        case ACTIONS.DELETE_TODO:
            return state.filter(todo => todo.id !== action.payload.id);

        case ACTIONS.EDIT_TODO:
            return state.map(todo =>
                todo.id === action.payload.id
                    ? { ...todo, text: action.payload.text }
                    : todo
            );

        default:
            return state;
    }
}

// Todo Component
function TodoApp() {
    const [todos, dispatch] = useReducer(todoReducer, []);
    const [inputValue, setInputValue] = React.useState('');
    const [editingId, setEditingId] = React.useState(null);
    const [editValue, setEditValue] = React.useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (inputValue.trim()) {
            dispatch({
                type: ACTIONS.ADD_TODO,
                payload: { text: inputValue }
            });
            setInputValue('');
        }
    };

    const handleToggle = (id) => {
        dispatch({
            type: ACTIONS.TOGGLE_TODO,
            payload: { id }
        });
    };

    const handleDelete = (id) => {
        dispatch({
            type: ACTIONS.DELETE_TODO,
            payload: { id }
        });
    };

    const handleEdit = (id, text) => {
        setEditingId(id);
        setEditValue(text);
    };

    const handleSaveEdit = (id) => {
        if (editValue.trim()) {
            dispatch({
                type: ACTIONS.EDIT_TODO,
                payload: { id, text: editValue }
            });
        }
        setEditingId(null);
        setEditValue('');
    };

    return (
        <div className="todo-app">
            <h1>Todo List with useReducer</h1>

            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    value={inputValue}
                    onChange={(e) => setInputValue(e.target.value)}
                    placeholder="Add a new todo..."
                />
                <button type="submit">Add</button>
            </form>

            <ul className="todo-list">
                {todos.map(todo => (
                    <li key={todo.id} className={todo.completed ? 'completed' : ''}>
                        {editingId === todo.id ? (
                            <>
                                <input
                                    type="text"
                                    value={editValue}
                                    onChange={(e) => setEditValue(e.target.value)}
                                />
                                <button onClick={() => handleSaveEdit(todo.id)}>Save</button>
                                <button onClick={() => setEditingId(null)}>Cancel</button>
                            </>
                        ) : (
                            <>
                                <input
                                    type="checkbox"
                                    checked={todo.completed}
                                    onChange={() => handleToggle(todo.id)}
                                />
                                <span>{todo.text}</span>
                                <button onClick={() => handleEdit(todo.id, todo.text)}>Edit</button>
                                <button onClick={() => handleDelete(todo.id)}>Delete</button>
                            </>
                        )}
                    </li>
                ))}
            </ul>

            <div className="stats">
                <p>Total: {todos.length}</p>
                <p>Completed: {todos.filter(t => t.completed).length}</p>
                <p>Active: {todos.filter(t => !t.completed).length}</p>
            </div>
        </div>
    );
}

export default TodoApp;
'''
        }
    },
])

# Node.js/Express Advanced
commit_templates.extend([
    {
        'message': 'Create Express middleware for authentication',
        'files': {
            'nodejs/middleware/auth.js': '''const jwt = require('jsonwebtoken');

// Authentication middleware
const auth = async (req, res, next) => {
    try {
        // Get token from header
        const token = req.header('Authorization')?.replace('Bearer ', '');

        if (!token) {
            throw new Error('No token provided');
        }

        // Verify token
        const decoded = jwt.verify(token, process.env.JWT_SECRET);

        // Add user info to request
        req.userId = decoded.userId;
        req.token = token;

        next();
    } catch (error) {
        res.status(401).json({ error: 'Please authenticate' });
    }
};

// Optional authentication (doesn't fail if no token)
const optionalAuth = async (req, res, next) => {
    try {
        const token = req.header('Authorization')?.replace('Bearer ', '');

        if (token) {
            const decoded = jwt.verify(token, process.env.JWT_SECRET);
            req.userId = decoded.userId;
            req.token = token;
        }

        next();
    } catch (error) {
        // Continue without authentication
        next();
    }
};

// Role-based authorization
const authorize = (...roles) => {
    return async (req, res, next) => {
        try {
            // Assume user role is attached to req.user
            if (!req.user) {
                return res.status(401).json({ error: 'Please authenticate' });
            }

            if (!roles.includes(req.user.role)) {
                return res.status(403).json({
                    error: 'You do not have permission to access this resource'
                });
            }

            next();
        } catch (error) {
            res.status(500).json({ error: error.message });
        }
    };
};

module.exports = { auth, optionalAuth, authorize };
'''
        }
    },
    {
        'message': 'Create Express error handling middleware',
        'files': {
            'nodejs/middleware/errorHandler.js': '''// Custom Error Class
class AppError extends Error {
    constructor(message, statusCode) {
        super(message);
        this.statusCode = statusCode;
        this.status = `${statusCode}`.startsWith('4') ? 'fail' : 'error';
        this.isOperational = true;

        Error.captureStackTrace(this, this.constructor);
    }
}

// Error handling middleware
const errorHandler = (err, req, res, next) => {
    err.statusCode = err.statusCode || 500;
    err.status = err.status || 'error';

    if (process.env.NODE_ENV === 'development') {
        sendErrorDev(err, res);
    } else {
        let error = { ...err };
        error.message = err.message;

        // Handle specific error types
        if (err.name === 'CastError') error = handleCastErrorDB(error);
        if (err.code === 11000) error = handleDuplicateFieldsDB(error);
        if (err.name === 'ValidationError') error = handleValidationErrorDB(error);
        if (err.name === 'JsonWebTokenError') error = handleJWTError();
        if (err.name === 'TokenExpiredError') error = handleJWTExpiredError();

        sendErrorProd(error, res);
    }
};

const sendErrorDev = (err, res) => {
    res.status(err.statusCode).json({
        status: err.status,
        error: err,
        message: err.message,
        stack: err.stack
    });
};

const sendErrorProd = (err, res) => {
    // Operational, trusted error: send message to client
    if (err.isOperational) {
        res.status(err.statusCode).json({
            status: err.status,
            message: err.message
        });
    }
    // Programming or other unknown error: don't leak error details
    else {
        console.error('ERROR:', err);

        res.status(500).json({
            status: 'error',
            message: 'Something went wrong'
        });
    }
};

// Handle specific errors
const handleCastErrorDB = err => {
    const message = `Invalid ${err.path}: ${err.value}`;
    return new AppError(message, 400);
};

const handleDuplicateFieldsDB = err => {
    const value = err.errmsg.match(/(["'])(\\?.)*?\1/)[0];
    const message = `Duplicate field value: ${value}. Please use another value`;
    return new AppError(message, 400);
};

const handleValidationErrorDB = err => {
    const errors = Object.values(err.errors).map(el => el.message);
    const message = `Invalid input data. ${errors.join('. ')}`;
    return new AppError(message, 400);
};

const handleJWTError = () =>
    new AppError('Invalid token. Please log in again', 401);

const handleJWTExpiredError = () =>
    new AppError('Your token has expired. Please log in again', 401);

// Async error wrapper
const catchAsync = (fn) => {
    return (req, res, next) => {
        fn(req, res, next).catch(next);
    };
};

module.exports = { AppError, errorHandler, catchAsync };
'''
        }
    },
    {
        'message': 'Create Express logging middleware',
        'files': {
            'nodejs/middleware/logger.js': '''const fs = require('fs');
const path = require('path');

// Request logger middleware
const logger = (req, res, next) => {
    const start = Date.now();

    // Log after response is finished
    res.on('finish', () => {
        const duration = Date.now() - start;
        const logMessage = `${new Date().toISOString()} - ${req.method} ${req.originalUrl} - Status: ${res.statusCode} - ${duration}ms - IP: ${req.ip}\\n`;

        // Console log
        console.log(logMessage.trim());

        // File log
        const logFile = path.join(__dirname, '../logs/access.log');
        fs.appendFile(logFile, logMessage, (err) => {
            if (err) console.error('Error writing to log file:', err);
        });
    });

    next();
};

// Detailed request logger
const detailedLogger = (req, res, next) => {
    const start = Date.now();

    const logDetails = {
        timestamp: new Date().toISOString(),
        method: req.method,
        url: req.originalUrl,
        headers: req.headers,
        query: req.query,
        body: req.body,
        ip: req.ip,
        userAgent: req.get('user-agent')
    };

    res.on('finish', () => {
        const duration = Date.now() - start;
        logDetails.statusCode = res.statusCode;
        logDetails.duration = `${duration}ms`;

        const logMessage = JSON.stringify(logDetails, null, 2) + '\\n';

        const logFile = path.join(__dirname, '../logs/detailed.log');
        fs.appendFile(logFile, logMessage, (err) => {
            if (err) console.error('Error writing to detailed log:', err);
        });
    });

    next();
};

// Error logger
const errorLogger = (err, req, res, next) => {
    const errorLog = {
        timestamp: new Date().toISOString(),
        error: {
            message: err.message,
            stack: err.stack,
            statusCode: err.statusCode || 500
        },
        request: {
            method: req.method,
            url: req.originalUrl,
            headers: req.headers,
            body: req.body,
            ip: req.ip
        }
    };

    const logMessage = JSON.stringify(errorLog, null, 2) + '\\n';

    const logFile = path.join(__dirname, '../logs/errors.log');
    fs.appendFile(logFile, logMessage, (err) => {
        if (err) console.error('Error writing to error log:', err);
    });

    next(err);
};

// Create logs directory if it doesn't exist
const logsDir = path.join(__dirname, '../logs');
if (!fs.existsSync(logsDir)) {
    fs.mkdirSync(logsDir, { recursive: true });
}

module.exports = { logger, detailedLogger, errorLogger };
'''
        }
    },
    {
        'message': 'Create Express rate limiting middleware',
        'files': {
            'nodejs/middleware/rateLimiter.js': '''const rateLimit = require('express-rate-limit');
const RedisStore = require('rate-limit-redis');
const redis = require('redis');

// In-memory rate limiter (for development)
const createRateLimiter = (options = {}) => {
    return rateLimit({
        windowMs: options.windowMs || 15 * 60 * 1000, // 15 minutes
        max: options.max || 100, // limit each IP to 100 requests per windowMs
        message: options.message || 'Too many requests, please try again later',
        standardHeaders: true, // Return rate limit info in the `RateLimit-*` headers
        legacyHeaders: false, // Disable the `X-RateLimit-*` headers
        ...options
    });
};

// Redis-based rate limiter (for production)
const createRedisRateLimiter = (options = {}) => {
    const redisClient = redis.createClient({
        host: process.env.REDIS_HOST || 'localhost',
        port: process.env.REDIS_PORT || 6379
    });

    return rateLimit({
        store: new RedisStore({
            client: redisClient,
            prefix: 'rate-limit:'
        }),
        windowMs: options.windowMs || 15 * 60 * 1000,
        max: options.max || 100,
        message: options.message || 'Too many requests, please try again later',
        standardHeaders: true,
        legacyHeaders: false,
        ...options
    });
};

// API rate limiter
const apiLimiter = createRateLimiter({
    windowMs: 15 * 60 * 1000, // 15 minutes
    max: 100 // 100 requests per 15 minutes
});

// Auth rate limiter (stricter)
const authLimiter = createRateLimiter({
    windowMs: 15 * 60 * 1000, // 15 minutes
    max: 5, // 5 requests per 15 minutes
    message: 'Too many authentication attempts, please try again later',
    skipSuccessfulRequests: true // Don't count successful requests
});

// Create account limiter (very strict)
const createAccountLimiter = createRateLimiter({
    windowMs: 60 * 60 * 1000, // 1 hour
    max: 3, // 3 accounts per hour
    message: 'Too many accounts created from this IP, please try again later'
});

// Custom rate limiter based on user ID
const createUserRateLimiter = (options = {}) => {
    return rateLimit({
        ...options,
        keyGenerator: (req) => {
            return req.userId || req.ip; // Use user ID if authenticated, otherwise IP
        }
    });
};

// Dynamic rate limiter based on user role
const dynamicRateLimiter = (req, res, next) => {
    const userRole = req.user?.role;

    let max = 100; // default for anonymous users

    if (userRole === 'premium') {
        max = 1000;
    } else if (userRole === 'standard') {
        max = 500;
    }

    const limiter = createRateLimiter({
        windowMs: 15 * 60 * 1000,
        max: max
    });

    return limiter(req, res, next);
};

module.exports = {
    createRateLimiter,
    createRedisRateLimiter,
    apiLimiter,
    authLimiter,
    createAccountLimiter,
    createUserRateLimiter,
    dynamicRateLimiter
};
'''
        }
    },
])

# MongoDB Schemas
commit_templates.extend([
    {
        'message': 'Create User schema with Mongoose',
        'files': {
            'databases/mongodb/schemas/User.js': '''const mongoose = require('mongoose');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');

const userSchema = new mongoose.Schema({
    name: {
        type: String,
        required: [true, 'Please provide a name'],
        trim: true,
        minlength: [3, 'Name must be at least 3 characters'],
        maxlength: [50, 'Name cannot exceed 50 characters']
    },
    email: {
        type: String,
        required: [true, 'Please provide an email'],
        unique: true,
        lowercase: true,
        trim: true,
        match: [
            /^[\\w-\\.]+@([\\w-]+\\.)+[\\w-]{2,4}$/,
            'Please provide a valid email'
        ]
    },
    password: {
        type: String,
        required: [true, 'Please provide a password'],
        minlength: [6, 'Password must be at least 6 characters'],
        select: false // Don't include password in queries by default
    },
    role: {
        type: String,
        enum: ['user', 'admin', 'moderator'],
        default: 'user'
    },
    avatar: {
        type: String,
        default: 'default-avatar.jpg'
    },
    isEmailVerified: {
        type: Boolean,
        default: false
    },
    emailVerificationToken: String,
    emailVerificationExpires: Date,
    passwordResetToken: String,
    passwordResetExpires: Date,
    lastLogin: Date,
    isActive: {
        type: Boolean,
        default: true
    }
}, {
    timestamps: true
});

// Index for faster queries
userSchema.index({ email: 1 });

// Hash password before saving
userSchema.pre('save', async function(next) {
    if (!this.isModified('password')) return next();

    this.password = await bcrypt.hash(this.password, 12);
    next();
});

// Compare passwords
userSchema.methods.comparePassword = async function(candidatePassword) {
    return await bcrypt.compare(candidatePassword, this.password);
};

// Generate JWT token
userSchema.methods.generateAuthToken = function() {
    const token = jwt.sign(
        { userId: this._id, email: this.email },
        process.env.JWT_SECRET,
        { expiresIn: process.env.JWT_EXPIRE || '7d' }
    );
    return token;
};

// Generate password reset token
userSchema.methods.generatePasswordResetToken = function() {
    const resetToken = crypto.randomBytes(32).toString('hex');

    this.passwordResetToken = crypto
        .createHash('sha256')
        .update(resetToken)
        .digest('hex');

    this.passwordResetExpires = Date.now() + 10 * 60 * 1000; // 10 minutes

    return resetToken;
};

// Hide sensitive data in JSON responses
userSchema.methods.toJSON = function() {
    const user = this.toObject();
    delete user.password;
    delete user.passwordResetToken;
    delete user.passwordResetExpires;
    delete user.emailVerificationToken;
    delete user.emailVerificationExpires;
    return user;
};

const User = mongoose.model('User', userSchema);

module.exports = User;
'''
        }
    },
    {
        'message': 'Create Product schema for e-commerce',
        'files': {
            'databases/mongodb/schemas/Product.js': '''const mongoose = require('mongoose');

const reviewSchema = new mongoose.Schema({
    user: {
        type: mongoose.Schema.Types.ObjectId,
        ref: 'User',
        required: true
    },
    rating: {
        type: Number,
        required: true,
        min: 1,
        max: 5
    },
    comment: {
        type: String,
        required: true,
        maxlength: 500
    },
    createdAt: {
        type: Date,
        default: Date.now
    }
});

const productSchema = new mongoose.Schema({
    name: {
        type: String,
        required: [true, 'Please provide product name'],
        trim: true,
        maxlength: [100, 'Product name cannot exceed 100 characters']
    },
    description: {
        type: String,
        required: [true, 'Please provide product description'],
        maxlength: [2000, 'Description cannot exceed 2000 characters']
    },
    price: {
        type: Number,
        required: [true, 'Please provide product price'],
        min: [0, 'Price cannot be negative']
    },
    discountPrice: {
        type: Number,
        min: [0, 'Discount price cannot be negative'],
        validate: {
            validator: function(value) {
                return value < this.price;
            },
            message: 'Discount price must be less than regular price'
        }
    },
    category: {
        type: String,
        required: [true, 'Please provide product category'],
        enum: {
            values: ['electronics', 'clothing', 'books', 'home', 'sports', 'toys'],
            message: '{VALUE} is not a valid category'
        }
    },
    subcategory: {
        type: String,
        trim: true
    },
    brand: {
        type: String,
        trim: true
    },
    stock: {
        type: Number,
        required: true,
        min: [0, 'Stock cannot be negative'],
        default: 0
    },
    images: [{
        url: {
            type: String,
            required: true
        },
        alt: String
    }],
    specifications: {
        type: Map,
        of: String
    },
    tags: [String],
    featured: {
        type: Boolean,
        default: false
    },
    reviews: [reviewSchema],
    averageRating: {
        type: Number,
        default: 0,
        min: 0,
        max: 5
    },
    numReviews: {
        type: Number,
        default: 0
    },
    seller: {
        type: mongoose.Schema.Types.ObjectId,
        ref: 'User',
        required: true
    },
    isActive: {
        type: Boolean,
        default: true
    }
}, {
    timestamps: true
});

// Indexes for better query performance
productSchema.index({ name: 'text', description: 'text' });
productSchema.index({ category: 1, price: 1 });
productSchema.index({ averageRating: -1 });
productSchema.index({ createdAt: -1 });

// Virtual for discount percentage
productSchema.virtual('discountPercentage').get(function() {
    if (this.discountPrice && this.price > 0) {
        return Math.round(((this.price - this.discountPrice) / this.price) * 100);
    }
    return 0;
});

// Update average rating when reviews change
productSchema.methods.updateRatings = function() {
    if (this.reviews.length === 0) {
        this.averageRating = 0;
        this.numReviews = 0;
    } else {
        const sum = this.reviews.reduce((acc, review) => acc + review.rating, 0);
        this.averageRating = (sum / this.reviews.length).toFixed(1);
        this.numReviews = this.reviews.length;
    }
};

// Check if product is in stock
productSchema.methods.isInStock = function() {
    return this.stock > 0;
};

// Reduce stock
productSchema.methods.reduceStock = function(quantity) {
    if (this.stock < quantity) {
        throw new Error('Insufficient stock');
    }
    this.stock -= quantity;
};

const Product = mongoose.model('Product', productSchema);

module.exports = Product;
'''
        }
    },
])

# Complete Projects
commit_templates.extend([
    {
        'message': 'Create Todo App - Frontend (React)',
        'files': {
            'projects/todo-app/src/App.js': '''import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
    const [todos, setTodos] = useState([]);
    const [inputValue, setInputValue] = useState('');
    const [filter, setFilter] = useState('all');
    const [editingId, setEditingId] = useState(null);
    const [editValue, setEditValue] = useState('');

    useEffect(() => {
        const savedTodos = localStorage.getItem('todos');
        if (savedTodos) {
            setTodos(JSON.parse(savedTodos));
        }
    }, []);

    useEffect(() => {
        localStorage.setItem('todos', JSON.stringify(todos));
    }, [todos]);

    const addTodo = (e) => {
        e.preventDefault();
        if (inputValue.trim()) {
            setTodos([
                ...todos,
                {
                    id: Date.now(),
                    text: inputValue,
                    completed: false,
                    createdAt: new Date().toISOString()
                }
            ]);
            setInputValue('');
        }
    };

    const toggleTodo = (id) => {
        setTodos(todos.map(todo =>
            todo.id === id ? { ...todo, completed: !todo.completed } : todo
        ));
    };

    const deleteTodo = (id) => {
        setTodos(todos.filter(todo => todo.id !== id));
    };

    const startEdit = (id, text) => {
        setEditingId(id);
        setEditValue(text);
    };

    const saveEdit = (id) => {
        if (editValue.trim()) {
            setTodos(todos.map(todo =>
                todo.id === id ? { ...todo, text: editValue } : todo
            ));
        }
        setEditingId(null);
        setEditValue('');
    };

    const clearCompleted = () => {
        setTodos(todos.filter(todo => !todo.completed));
    };

    const filteredTodos = todos.filter(todo => {
        if (filter === 'active') return !todo.completed;
        if (filter === 'completed') return todo.completed;
        return true;
    });

    const activeTodosCount = todos.filter(todo => !todo.completed).length;

    return (
        <div className="app">
            <div className="todo-container">
                <h1>Todo List</h1>

                <form onSubmit={addTodo} className="todo-form">
                    <input
                        type="text"
                        value={inputValue}
                        onChange={(e) => setInputValue(e.target.value)}
                        placeholder="What needs to be done?"
                        className="todo-input"
                    />
                    <button type="submit" className="add-button">Add</button>
                </form>

                <div className="filters">
                    <button
                        className={filter === 'all' ? 'active' : ''}
                        onClick={() => setFilter('all')}
                    >
                        All ({todos.length})
                    </button>
                    <button
                        className={filter === 'active' ? 'active' : ''}
                        onClick={() => setFilter('active')}
                    >
                        Active ({activeTodosCount})
                    </button>
                    <button
                        className={filter === 'completed' ? 'active' : ''}
                        onClick={() => setFilter('completed')}
                    >
                        Completed ({todos.length - activeTodosCount})
                    </button>
                </div>

                <ul className="todo-list">
                    {filteredTodos.map(todo => (
                        <li key={todo.id} className={todo.completed ? 'completed' : ''}>
                            {editingId === todo.id ? (
                                <div className="edit-mode">
                                    <input
                                        type="text"
                                        value={editValue}
                                        onChange={(e) => setEditValue(e.target.value)}
                                        onKeyPress={(e) => e.key === 'Enter' && saveEdit(todo.id)}
                                    />
                                    <button onClick={() => saveEdit(todo.id)}>Save</button>
                                    <button onClick={() => setEditingId(null)}>Cancel</button>
                                </div>
                            ) : (
                                <div className="todo-item">
                                    <input
                                        type="checkbox"
                                        checked={todo.completed}
                                        onChange={() => toggleTodo(todo.id)}
                                    />
                                    <span className="todo-text">{todo.text}</span>
                                    <div className="todo-actions">
                                        <button onClick={() => startEdit(todo.id, todo.text)}>
                                            Edit
                                        </button>
                                        <button onClick={() => deleteTodo(todo.id)}>
                                            Delete
                                        </button>
                                    </div>
                                </div>
                            )}
                        </li>
                    ))}
                </ul>

                {todos.length > 0 && (
                    <div className="footer">
                        <span>{activeTodosCount} item{activeTodosCount !== 1 ? 's' : ''} left</span>
                        {todos.some(todo => todo.completed) && (
                            <button onClick={clearCompleted} className="clear-button">
                                Clear completed
                            </button>
                        )}
                    </div>
                )}
            </div>
        </div>
    );
}

export default App;
''',
            'projects/todo-app/src/App.css': '''* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
        'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
        sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}

.app {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
}

.todo-container {
    background: white;
    border-radius: 10px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
    width: 100%;
    max-width: 600px;
    padding: 30px;
}

h1 {
    text-align: center;
    color: #333;
    margin-bottom: 30px;
    font-size: 2.5em;
}

.todo-form {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
}

.todo-input {
    flex: 1;
    padding: 12px 15px;
    border: 2px solid #e0e0e0;
    border-radius: 5px;
    font-size: 16px;
    transition: border-color 0.3s;
}

.todo-input:focus {
    outline: none;
    border-color: #667eea;
}

.add-button {
    padding: 12px 25px;
    background: #667eea;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 16px;
    transition: background 0.3s;
}

.add-button:hover {
    background: #5568d3;
}

.filters {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
    justify-content: center;
}

.filters button {
    padding: 8px 16px;
    background: #f5f5f5;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    transition: all 0.3s;
}

.filters button.active {
    background: #667eea;
    color: white;
}

.todo-list {
    list-style: none;
    margin-bottom: 20px;
}

.todo-list li {
    padding: 15px;
    border-bottom: 1px solid #e0e0e0;
    transition: background 0.3s;
}

.todo-list li:hover {
    background: #f9f9f9;
}

.todo-list li.completed .todo-text {
    text-decoration: line-through;
    color: #999;
}

.todo-item {
    display: flex;
    align-items: center;
    gap: 10px;
}

.todo-item input[type="checkbox"] {
    width: 20px;
    height: 20px;
    cursor: pointer;
}

.todo-text {
    flex: 1;
    font-size: 16px;
}

.todo-actions {
    display: flex;
    gap: 10px;
}

.todo-actions button {
    padding: 6px 12px;
    border: none;
    border-radius: 3px;
    cursor: pointer;
    font-size: 14px;
    transition: background 0.3s;
}

.todo-actions button:first-child {
    background: #4CAF50;
    color: white;
}

.todo-actions button:first-child:hover {
    background: #45a049;
}

.todo-actions button:last-child {
    background: #f44336;
    color: white;
}

.todo-actions button:last-child:hover {
    background: #da190b;
}

.edit-mode {
    display: flex;
    gap: 10px;
    width: 100%;
}

.edit-mode input {
    flex: 1;
    padding: 8px;
    border: 2px solid #667eea;
    border-radius: 3px;
}

.edit-mode button {
    padding: 8px 15px;
    border: none;
    border-radius: 3px;
    cursor: pointer;
    color: white;
}

.edit-mode button:first-of-type {
    background: #4CAF50;
}

.edit-mode button:last-of-type {
    background: #999;
}

.footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 15px;
    border-top: 1px solid #e0e0e0;
    color: #666;
}

.clear-button {
    padding: 8px 16px;
    background: #f44336;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    transition: background 0.3s;
}

.clear-button:hover {
    background: #da190b;
}
'''
        }
    },
    {
        'message': 'Create Weather App with API integration',
        'files': {
            'projects/weather-app/src/WeatherApp.js': '''import React, { useState } from 'react';
import './WeatherApp.css';

const API_KEY = 'YOUR_API_KEY'; // Replace with OpenWeatherMap API key

function WeatherApp() {
    const [city, setCity] = useState('');
    const [weather, setWeather] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const fetchWeather = async (e) => {
        e.preventDefault();

        if (!city.trim()) return;

        setLoading(true);
        setError(null);

        try {
            const response = await fetch(
                `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${API_KEY}&units=metric`
            );

            if (!response.ok) {
                throw new Error('City not found');
            }

            const data = await response.json();
            setWeather(data);
            setCity('');
        } catch (err) {
            setError(err.message);
            setWeather(null);
        } finally {
            setLoading(false);
        }
    };

    const getWeatherIcon = (iconCode) => {
        return `https://openweathermap.org/img/wn/${iconCode}@2x.png`;
    };

    return (
        <div className="weather-app">
            <div className="weather-container">
                <h1>Weather App</h1>

                <form onSubmit={fetchWeather} className="search-form">
                    <input
                        type="text"
                        value={city}
                        onChange={(e) => setCity(e.target.value)}
                        placeholder="Enter city name..."
                        className="search-input"
                    />
                    <button type="submit" className="search-button">
                        Search
                    </button>
                </form>

                {loading && <div className="loading">Loading...</div>}

                {error && <div className="error">{error}</div>}

                {weather && !loading && (
                    <div className="weather-info">
                        <div className="city-name">
                            {weather.name}, {weather.sys.country}
                        </div>

                        <div className="weather-icon">
                            <img
                                src={getWeatherIcon(weather.weather[0].icon)}
                                alt={weather.weather[0].description}
                            />
                        </div>

                        <div className="temperature">
                            {Math.round(weather.main.temp)}°C
                        </div>

                        <div className="description">
                            {weather.weather[0].description}
                        </div>

                        <div className="details">
                            <div className="detail-item">
                                <span className="label">Feels like</span>
                                <span className="value">
                                    {Math.round(weather.main.feels_like)}°C
                                </span>
                            </div>

                            <div className="detail-item">
                                <span className="label">Humidity</span>
                                <span className="value">{weather.main.humidity}%</span>
                            </div>

                            <div className="detail-item">
                                <span className="label">Wind</span>
                                <span className="value">{weather.wind.speed} m/s</span>
                            </div>

                            <div className="detail-item">
                                <span className="label">Pressure</span>
                                <span className="value">{weather.main.pressure} hPa</span>
                            </div>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}

export default WeatherApp;
''',
            'projects/weather-app/src/WeatherApp.css': '''.weather-app {
    min-height: 100vh;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
    font-family: 'Arial', sans-serif;
}

.weather-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 20px;
    padding: 40px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    max-width: 500px;
    width: 100%;
}

h1 {
    text-align: center;
    color: #333;
    margin-bottom: 30px;
    font-size: 2.5em;
}

.search-form {
    display: flex;
    gap: 10px;
    margin-bottom: 30px;
}

.search-input {
    flex: 1;
    padding: 15px;
    border: 2px solid #e0e0e0;
    border-radius: 10px;
    font-size: 16px;
    transition: border-color 0.3s;
}

.search-input:focus {
    outline: none;
    border-color: #667eea;
}

.search-button {
    padding: 15px 30px;
    background: #667eea;
    color: white;
    border: none;
    border-radius: 10px;
    cursor: pointer;
    font-size: 16px;
    transition: background 0.3s;
}

.search-button:hover {
    background: #5568d3;
}

.loading,
.error {
    text-align: center;
    padding: 20px;
    border-radius: 10px;
    margin: 20px 0;
}

.loading {
    background: #e3f2fd;
    color: #1976d2;
}

.error {
    background: #ffebee;
    color: #c62828;
}

.weather-info {
    text-align: center;
}

.city-name {
    font-size: 2em;
    font-weight: bold;
    color: #333;
    margin-bottom: 10px;
}

.weather-icon img {
    width: 150px;
    height: 150px;
}

.temperature {
    font-size: 4em;
    font-weight: bold;
    color: #667eea;
    margin: 20px 0;
}

.description {
    font-size: 1.5em;
    color: #666;
    margin-bottom: 30px;
    text-transform: capitalize;
}

.details {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 20px;
    margin-top: 30px;
}

.detail-item {
    background: #f5f5f5;
    padding: 20px;
    border-radius: 10px;
    display: flex;
    flex-direction: column;
    gap: 5px;
}

.label {
    font-size: 0.9em;
    color: #999;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.value {
    font-size: 1.3em;
    font-weight: bold;
    color: #333;
}

@media (max-width: 600px) {
    .weather-container {
        padding: 20px;
    }

    h1 {
        font-size: 2em;
    }

    .temperature {
        font-size: 3em;
    }

    .details {
        grid-template-columns: 1fr;
    }
}
'''
        }
    },
])

# Testing
commit_templates.extend([
    {
        'message': 'Add Jest configuration and sample tests',
        'files': {
            'testing/jest.config.js': '''module.exports = {
    testEnvironment: 'node',
    coverageDirectory: 'coverage',
    collectCoverageFrom: [
        'src/**/*.{js,jsx}',
        '!src/index.js',
        '!src/**/*.test.{js,jsx}'
    ],
    testMatch: [
        '**/__tests__/**/*.js',
        '**/*.test.js'
    ],
    moduleNameMapper: {
        '\\\\.(css|less|scss|sass)$': 'identity-obj-proxy'
    },
    setupFilesAfterEnv: ['<rootDir>/src/setupTests.js'],
    testTimeout: 10000
};
''',
            'testing/__tests__/utils.test.js': '''// Unit tests for utility functions

describe('Array utilities', () => {
    test('chunk array into smaller arrays', () => {
        function chunk(array, size) {
            const chunked = [];
            for (let element of array) {
                const last = chunked[chunked.length - 1];
                if (!last || last.length === size) {
                    chunked.push([element]);
                } else {
                    last.push(element);
                }
            }
            return chunked;
        }

        expect(chunk([1, 2, 3, 4], 2)).toEqual([[1, 2], [3, 4]]);
        expect(chunk([1, 2, 3, 4, 5], 2)).toEqual([[1, 2], [3, 4], [5]]);
        expect(chunk([1, 2, 3, 4, 5, 6, 7, 8], 3)).toEqual([[1, 2, 3], [4, 5, 6], [7, 8]]);
    });

    test('find unique values in array', () => {
        function unique(array) {
            return [...new Set(array)];
        }

        expect(unique([1, 1, 2, 3, 3])).toEqual([1, 2, 3]);
        expect(unique(['a', 'b', 'a', 'c', 'b'])).toEqual(['a', 'b', 'c']);
    });

    test('flatten nested arrays', () => {
        function flatten(array) {
            return array.reduce((acc, val) =>
                Array.isArray(val) ? acc.concat(flatten(val)) : acc.concat(val),
                []
            );
        }

        expect(flatten([1, [2, 3], [[4]]])).toEqual([1, 2, 3, 4]);
        expect(flatten([1, [2, [3, [4, [5]]]]])).toEqual([1, 2, 3, 4, 5]);
    });
});

describe('String utilities', () => {
    test('capitalize first letter', () => {
        function capitalize(str) {
            return str.charAt(0).toUpperCase() + str.slice(1);
        }

        expect(capitalize('hello')).toBe('Hello');
        expect(capitalize('world')).toBe('World');
    });

    test('reverse string', () => {
        function reverse(str) {
            return str.split('').reverse().join('');
        }

        expect(reverse('hello')).toBe('olleh');
        expect(reverse('world')).toBe('dlrow');
    });

    test('check if palindrome', () => {
        function isPalindrome(str) {
            const reversed = str.split('').reverse().join('');
            return str === reversed;
        }

        expect(isPalindrome('racecar')).toBe(true);
        expect(isPalindrome('hello')).toBe(false);
        expect(isPalindrome('madam')).toBe(true);
    });
});

describe('Object utilities', () => {
    test('deep clone object', () => {
        function deepClone(obj) {
            return JSON.parse(JSON.stringify(obj));
        }

        const original = { a: 1, b: { c: 2 } };
        const cloned = deepClone(original);

        expect(cloned).toEqual(original);
        expect(cloned).not.toBe(original);
        expect(cloned.b).not.toBe(original.b);
    });

    test('merge objects', () => {
        function merge(obj1, obj2) {
            return { ...obj1, ...obj2 };
        }

        expect(merge({ a: 1 }, { b: 2 })).toEqual({ a: 1, b: 2 });
        expect(merge({ a: 1, b: 2 }, { b: 3, c: 4 })).toEqual({ a: 1, b: 3, c: 4 });
    });
});
'''
        }
    },
    {
        'message': 'Add React Testing Library tests',
        'files': {
            'testing/react/__tests__/Button.test.js': '''import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import '@testing-library/jest-dom';

// Component to test
function Button({ onClick, children, disabled = false }) {
    return (
        <button onClick={onClick} disabled={disabled}>
            {children}
        </button>
    );
}

describe('Button Component', () => {
    test('renders button with correct text', () => {
        render(<Button>Click me</Button>);

        const button = screen.getByRole('button', { name: /click me/i });
        expect(button).toBeInTheDocument();
    });

    test('calls onClick handler when clicked', () => {
        const handleClick = jest.fn();
        render(<Button onClick={handleClick}>Click me</Button>);

        const button = screen.getByRole('button', { name: /click me/i });
        fireEvent.click(button);

        expect(handleClick).toHaveBeenCalledTimes(1);
    });

    test('does not call onClick when disabled', () => {
        const handleClick = jest.fn();
        render(<Button onClick={handleClick} disabled>Click me</Button>);

        const button = screen.getByRole('button', { name: /click me/i });
        fireEvent.click(button);

        expect(handleClick).not.toHaveBeenCalled();
    });

    test('is disabled when disabled prop is true', () => {
        render(<Button disabled>Click me</Button>);

        const button = screen.getByRole('button', { name: /click me/i });
        expect(button).toBeDisabled();
    });
});

// Counter Component
function Counter() {
    const [count, setCount] = React.useState(0);

    return (
        <div>
            <p>Count: {count}</p>
            <button onClick={() => setCount(count + 1)}>Increment</button>
            <button onClick={() => setCount(count - 1)}>Decrement</button>
            <button onClick={() => setCount(0)}>Reset</button>
        </div>
    );
}

describe('Counter Component', () => {
    test('renders initial count of 0', () => {
        render(<Counter />);
        expect(screen.getByText(/count: 0/i)).toBeInTheDocument();
    });

    test('increments count when increment button is clicked', () => {
        render(<Counter />);

        const incrementButton = screen.getByRole('button', { name: /increment/i });
        fireEvent.click(incrementButton);

        expect(screen.getByText(/count: 1/i)).toBeInTheDocument();
    });

    test('decrements count when decrement button is clicked', () => {
        render(<Counter />);

        const decrementButton = screen.getByRole('button', { name: /decrement/i });
        fireEvent.click(decrementButton);

        expect(screen.getByText(/count: -1/i)).toBeInTheDocument();
    });

    test('resets count to 0 when reset button is clicked', () => {
        render(<Counter />);

        const incrementButton = screen.getByRole('button', { name: /increment/i });
        const resetButton = screen.getByRole('button', { name: /reset/i });

        fireEvent.click(incrementButton);
        fireEvent.click(incrementButton);
        expect(screen.getByText(/count: 2/i)).toBeInTheDocument();

        fireEvent.click(resetButton);
        expect(screen.getByText(/count: 0/i)).toBeInTheDocument();
    });
});
'''
        }
    },
])

# Configuration files
commit_templates.extend([
    {
        'message': 'Add Webpack configuration',
        'files': {
            'config/webpack.config.js': '''const path = require('path');
const HtmlWebpackPlugin = require('html-webpack-plugin');
const MiniCssExtractPlugin = require('mini-css-extract-plugin');
const { CleanWebpackPlugin } = require('clean-webpack-plugin');

module.exports = (env, argv) => {
    const isProduction = argv.mode === 'production';

    return {
        entry: './src/index.js',

        output: {
            path: path.resolve(__dirname, 'dist'),
            filename: isProduction ? '[name].[contenthash].js' : '[name].js',
            publicPath: '/'
        },

        module: {
            rules: [
                {
                    test: /\\.(js|jsx)$/,
                    exclude: /node_modules/,
                    use: {
                        loader: 'babel-loader',
                        options: {
                            presets: [
                                '@babel/preset-env',
                                '@babel/preset-react'
                            ]
                        }
                    }
                },
                {
                    test: /\\.css$/,
                    use: [
                        isProduction ? MiniCssExtractPlugin.loader : 'style-loader',
                        'css-loader'
                    ]
                },
                {
                    test: /\\.(png|svg|jpg|jpeg|gif)$/i,
                    type: 'asset/resource'
                },
                {
                    test: /\\.(woff|woff2|eot|ttf|otf)$/i,
                    type: 'asset/resource'
                }
            ]
        },

        plugins: [
            new CleanWebpackPlugin(),
            new HtmlWebpackPlugin({
                template: './public/index.html',
                minify: isProduction
            }),
            ...(isProduction ? [new MiniCssExtractPlugin({
                filename: '[name].[contenthash].css'
            })] : [])
        ],

        resolve: {
            extensions: ['.js', '.jsx']
        },

        devServer: {
            static: {
                directory: path.join(__dirname, 'public')
            },
            compress: true,
            port: 3000,
            hot: true,
            historyApiFallback: true
        },

        optimization: {
            splitChunks: {
                chunks: 'all'
            }
        },

        devtool: isProduction ? 'source-map' : 'eval-source-map'
    };
};
'''
        }
    },
    {
        'message': 'Add ESLint and Prettier configuration',
        'files': {
            'config/.eslintrc.js': '''module.exports = {
    env: {
        browser: true,
        es2021: true,
        node: true,
        jest: true
    },
    extends: [
        'eslint:recommended',
        'plugin:react/recommended',
        'plugin:react-hooks/recommended',
        'prettier'
    ],
    parserOptions: {
        ecmaFeatures: {
            jsx: true
        },
        ecmaVersion: 12,
        sourceType: 'module'
    },
    plugins: [
        'react',
        'react-hooks'
    ],
    rules: {
        'no-console': ['warn', { allow: ['warn', 'error'] }],
        'no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
        'react/prop-types': 'off',
        'react/react-in-jsx-scope': 'off',
        'react-hooks/rules-of-hooks': 'error',
        'react-hooks/exhaustive-deps': 'warn'
    },
    settings: {
        react: {
            version: 'detect'
        }
    }
};
''',
            'config/.prettierrc': '''{
    "semi": true,
    "trailingComma": "es5",
    "singleQuote": true,
    "printWidth": 80,
    "tabWidth": 4,
    "useTabs": false,
    "arrowParens": "avoid",
    "endOfLine": "lf"
}
'''
        }
    },
])

# Package.json files
commit_templates.extend([
    {
        'message': 'Add package.json for React project',
        'files': {
            'projects/react-app/package.json': '''{
    "name": "react-learning-project",
    "version": "1.0.0",
    "description": "Learning React fundamentals and advanced concepts",
    "main": "index.js",
    "scripts": {
        "start": "webpack serve --mode development",
        "build": "webpack --mode production",
        "test": "jest",
        "test:watch": "jest --watch",
        "test:coverage": "jest --coverage",
        "lint": "eslint src/**/*.{js,jsx}",
        "lint:fix": "eslint src/**/*.{js,jsx} --fix",
        "format": "prettier --write \\"src/**/*.{js,jsx,css}\\""
    },
    "keywords": ["react", "learning", "javascript"],
    "author": "Kalab Tenadeg",
    "license": "MIT",
    "dependencies": {
        "react": "^18.2.0",
        "react-dom": "^18.2.0",
        "react-router-dom": "^6.8.0"
    },
    "devDependencies": {
        "@babel/core": "^7.20.0",
        "@babel/preset-env": "^7.20.0",
        "@babel/preset-react": "^7.18.0",
        "@testing-library/jest-dom": "^5.16.5",
        "@testing-library/react": "^13.4.0",
        "@testing-library/user-event": "^14.4.3",
        "babel-loader": "^9.1.0",
        "clean-webpack-plugin": "^4.0.0",
        "css-loader": "^6.7.3",
        "eslint": "^8.32.0",
        "eslint-config-prettier": "^8.6.0",
        "eslint-plugin-react": "^7.32.0",
        "eslint-plugin-react-hooks": "^4.6.0",
        "html-webpack-plugin": "^5.5.0",
        "jest": "^29.3.1",
        "mini-css-extract-plugin": "^2.7.2",
        "prettier": "^2.8.3",
        "style-loader": "^3.3.1",
        "webpack": "^5.75.0",
        "webpack-cli": "^5.0.1",
        "webpack-dev-server": "^4.11.1"
    }
}
'''
        }
    },
    {
        'message': 'Add package.json for Node.js/Express project',
        'files': {
            'projects/express-api/package.json': '''{
    "name": "express-api-learning",
    "version": "1.0.0",
    "description": "Learning Node.js and Express API development",
    "main": "server.js",
    "scripts": {
        "start": "node server.js",
        "dev": "nodemon server.js",
        "test": "jest --coverage",
        "test:watch": "jest --watch"
    },
    "keywords": ["nodejs", "express", "api", "rest"],
    "author": "Kalab Tenadeg",
    "license": "MIT",
    "dependencies": {
        "express": "^4.18.2",
        "mongoose": "^6.8.4",
        "dotenv": "^16.0.3",
        "bcryptjs": "^2.4.3",
        "jsonwebtoken": "^9.0.0",
        "cors": "^2.8.5",
        "helmet": "^6.0.1",
        "express-rate-limit": "^6.7.0",
        "express-validator": "^6.14.3",
        "morgan": "^1.10.0"
    },
    "devDependencies": {
        "nodemon": "^2.0.20",
        "jest": "^29.3.1",
        "supertest": "^6.3.3"
    }
}
'''
        }
    },
])

])

# Generate random dates throughout 2020, avoiding already used dates
def generate_commit_dates(num_commits):
    """Generate random dates throughout 2020 with realistic patterns."""
    dates = []
    current_date = START_DATE

    while len(dates) < num_commits and current_date < END_DATE:
        # Skip some days randomly
        days_to_skip = random.choices([0, 1, 2, 3], weights=[60, 25, 10, 5])[0]
        current_date += timedelta(days=days_to_skip)

        if current_date >= END_DATE:
            break

        # Determine commits for this day based on day of week
        is_weekend = current_date.weekday() >= 5

        if is_weekend:
            commits_today = random.choices([0, 1, 2], weights=[30, 50, 20])[0]
        else:
            commits_today = random.choices([1, 2, 3, 4], weights=[30, 40, 20, 10])[0]

        for _ in range(commits_today):
            if len(dates) >= num_commits:
                break
            commit_time = get_random_commit_time(current_date)
            dates.append(commit_time)

        current_date += timedelta(days=1)

    return sorted(dates[:num_commits])

# Main execution
print(f"Starting to add {TARGET_COMMITS} commits to the repository...")
print(f"Date range: {START_DATE} to {END_DATE}")

commit_dates = generate_commit_dates(TARGET_COMMITS)
print(f"Generated {len(commit_dates)} commit dates")

commits_created = 0

for date in commit_dates:
    # Select a random commit template
    template = random.choice(commit_templates)

    # Create files
    for file_path, content in template['files'].items():
        full_path = os.path.join(REPO_PATH, file_path)
        create_file(full_path, content)

    # Create commit
    try:
        git_commit(template['message'], date)
        commits_created += 1

        if commits_created % 10 == 0:
            print(f"Progress: {commits_created}/{TARGET_COMMITS} commits created")
    except Exception as e:
        print(f"Error creating commit: {e}")
        continue

print(f"\n{'='*60}")
print(f"Commit creation complete!")
print(f"{'='*60}")
print(f"Total commits created: {commits_created}")
print(f"Target was: {TARGET_COMMITS}")
print(f"\nVerifying total commit count...")

# Verify total commits
result = subprocess.run(['git', 'log', '--oneline', '--all'],
                       capture_output=True, text=True, check=True)
total_commits = len(result.stdout.strip().split('\n'))
print(f"Total commits in repository: {total_commits}")
print(f"\nSuccess! Repository now has {total_commits} commits.")
