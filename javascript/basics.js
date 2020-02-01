// JavaScript Variables and Data Types

// Variables - let, const, var
let name = "John Doe";
const birthYear = 1995;
var city = "New York";  // old way, prefer let/const

// Data Types

// 1. String
let firstName = "Jane";
let lastName = 'Smith';
let fullName = `${firstName} ${lastName}`;  // Template literal

// 2. Number
let age = 25;
let price = 19.99;
let temperature = -5;

// 3. Boolean
let isStudent = true;
let hasLicense = false;

// 4. Array
let fruits = ["apple", "banana", "orange"];
let numbers = [1, 2, 3, 4, 5];
let mixed = [1, "hello", true, null];

// 5. Object
let person = {
    firstName: "John",
    lastName: "Doe",
    age: 30,
    isEmployed: true,
    address: {
        street: "123 Main St",
        city: "Boston"
    }
};

// 6. Null and Undefined
let emptyValue = null;
let notDefined;

// typeof operator
console.log(typeof name);       // "string"
console.log(typeof age);        // "number"
console.log(typeof isStudent);  // "boolean"
console.log(typeof fruits);     // "object"
console.log(typeof person);     // "object"
console.log(typeof emptyValue); // "object" (known quirk)
console.log(typeof notDefined); // "undefined"

// Type conversion
let stringNumber = "25";
let converted = Number(stringNumber);
console.log(converted + 5);  // 30