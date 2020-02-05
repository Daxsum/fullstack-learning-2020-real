// Advanced Array Methods

let numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// MAP - Transform each element
let doubled = numbers.map(num => num * 2);
console.log("Doubled:", doubled);

let squared = numbers.map(num => num ** 2);
console.log("Squared:", squared);

// FILTER - Keep elements that match condition
let evens = numbers.filter(num => num % 2 === 0);
console.log("Even numbers:", evens);

let greaterThanFive = numbers.filter(num => num > 5);
console.log("Greater than 5:", greaterThanFive);

// REDUCE - Combine all elements into single value
let sum = numbers.reduce((acc, num) => acc + num, 0);
console.log("Sum:", sum);

let product = numbers.reduce((acc, num) => acc * num, 1);
console.log("Product:", product);

// FIND - Get first element that matches
let firstEven = numbers.find(num => num % 2 === 0);
console.log("First even:", firstEven);

// FINDINDEX - Get index of first match
let indexOfEight = numbers.findIndex(num => num === 8);
console.log("Index of 8:", indexOfEight);

// SOME - Check if any element matches
let hasLargeNumber = numbers.some(num => num > 100);
console.log("Has number > 100:", hasLargeNumber);

// EVERY - Check if all elements match
let allPositive = numbers.every(num => num > 0);
console.log("All positive:", allPositive);

// FOREACH - Execute function for each element
console.log("\nForEach iteration:");
numbers.forEach((num, index) => {
    console.log(`Index ${index}: ${num}`);
});

// Chaining methods
let result = numbers
    .filter(num => num % 2 === 0)
    .map(num => num * 3)
    .reduce((acc, num) => acc + num, 0);

console.log("\nChained result:", result);

// Working with objects
let users = [
    { name: "John", age: 25, active: true },
    { name: "Jane", age: 30, active: false },
    { name: "Bob", age: 35, active: true },
    { name: "Alice", age: 28, active: true }
];

let activeUsers = users.filter(user => user.active);
console.log("\nActive users:", activeUsers);

let names = users.map(user => user.name);
console.log("Names:", names);

let totalAge = users.reduce((sum, user) => sum + user.age, 0);
let averageAge = totalAge / users.length;
console.log("Average age:", averageAge);