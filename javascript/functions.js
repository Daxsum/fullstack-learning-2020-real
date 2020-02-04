// JavaScript Functions

// Function Declaration
function greet(name) {
    return "Hello, " + name + "!";
}

console.log(greet("John"));
console.log(greet("Jane"));

// Function with multiple parameters
function add(a, b) {
    return a + b;
}

console.log("5 + 3 =", add(5, 3));

// Function Expression
const multiply = function(a, b) {
    return a * b;
};

console.log("4 * 5 =", multiply(4, 5));

// Arrow Function
const subtract = (a, b) => {
    return a - b;
};

// Shortened arrow function
const divide = (a, b) => a / b;

console.log("10 - 3 =", subtract(10, 3));
console.log("20 / 4 =", divide(20, 4));

// Default Parameters
function introduce(name, age = 25) {
    return `My name is ${name} and I'm ${age} years old`;
}

console.log(introduce("John"));
console.log(introduce("Jane", 30));

// Rest Parameters
function sum(...numbers) {
    let total = 0;
    for (let num of numbers) {
        total += num;
    }
    return total;
}

console.log("Sum:", sum(1, 2, 3, 4, 5));

// Function returning object
function createPerson(name, age) {
    return {
        name: name,
        age: age,
        greet: function() {
            return `Hi, I'm ${this.name}`;
        }
    };
}

let person = createPerson("John", 30);
console.log(person.greet());

// Callback functions
function processArray(arr, callback) {
    let result = [];
    for (let item of arr) {
        result.push(callback(item));
    }
    return result;
}

let numbers = [1, 2, 3, 4, 5];
let doubled = processArray(numbers, num => num * 2);
console.log("Doubled:", doubled);