// JavaScript Loops

// For Loop
console.log("=== For Loop ===");
for (let i = 0; i < 5; i++) {
    console.log("Iteration:", i);
}

// Loop through array
let fruits = ["apple", "banana", "orange", "grape"];
for (let i = 0; i < fruits.length; i++) {
    console.log(`Fruit ${i + 1}:`, fruits[i]);
}

// While Loop
console.log("\n=== While Loop ===");
let count = 0;
while (count < 5) {
    console.log("Count:", count);
    count++;
}

// Do-While Loop
console.log("\n=== Do-While Loop ===");
let num = 0;
do {
    console.log("Number:", num);
    num++;
} while (num < 5);

// For...of Loop (iterating values)
console.log("\n=== For...of Loop ===");
for (let fruit of fruits) {
    console.log("Fruit:", fruit);
}

// For...in Loop (iterating keys/indices)
console.log("\n=== For...in Loop ===");
let person = {
    name: "John",
    age: 30,
    city: "New York"
};

for (let key in person) {
    console.log(`${key}: ${person[key]}`);
}

// Break statement
console.log("\n=== Break Example ===");
for (let i = 0; i < 10; i++) {
    if (i === 5) {
        console.log("Breaking at 5");
        break;
    }
    console.log(i);
}

// Continue statement
console.log("\n=== Continue Example ===");
for (let i = 0; i < 10; i++) {
    if (i % 2 === 0) {
        continue;  // Skip even numbers
    }
    console.log("Odd number:", i);
}

// Nested loops
console.log("\n=== Nested Loops ===");
for (let i = 1; i <= 3; i++) {
    for (let j = 1; j <= 3; j++) {
        console.log(`i=${i}, j=${j}`);
    }
}