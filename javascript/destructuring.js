// JavaScript Destructuring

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
