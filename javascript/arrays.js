// JavaScript Arrays and Methods

// Creating arrays
let fruits = ["apple", "banana", "orange"];
let numbers = [1, 2, 3, 4, 5];
let mixed = [1, "hello", true, null, {name: "John"}];

// Array length
console.log("Fruits count:", fruits.length);

// Accessing elements
console.log("First fruit:", fruits[0]);
console.log("Last fruit:", fruits[fruits.length - 1]);

// Adding elements
fruits.push("grape");           // Add to end
console.log("After push:", fruits);

fruits.unshift("strawberry");   // Add to beginning
console.log("After unshift:", fruits);

// Removing elements
let lastFruit = fruits.pop();   // Remove from end
console.log("Removed:", lastFruit);

let firstFruit = fruits.shift(); // Remove from beginning
console.log("Removed:", firstFruit);

// Finding elements
let index = fruits.indexOf("banana");
console.log("Banana is at index:", index);

let hasMango = fruits.includes("mango");
console.log("Has mango:", hasMango);

// Slicing (doesn't modify original)
let citrus = fruits.slice(1, 3);
console.log("Sliced:", citrus);
console.log("Original:", fruits);

// Splicing (modifies original)
let removed = fruits.splice(1, 2, "kiwi", "mango");
console.log("Removed:", removed);
console.log("After splice:", fruits);

// Joining arrays
let veggies = ["carrot", "broccoli"];
let food = fruits.concat(veggies);
console.log("Combined:", food);

// Array to string
console.log("Joined:", fruits.join(", "));

// Reversing
let reversed = [1, 2, 3, 4, 5].reverse();
console.log("Reversed:", reversed);

// Sorting
let names = ["Charlie", "Alice", "Bob"];
names.sort();
console.log("Sorted names:", names);

let nums = [3, 1, 4, 1, 5, 9, 2, 6];
nums.sort((a, b) => a - b);
console.log("Sorted numbers:", nums);