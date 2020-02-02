// JavaScript Conditionals

// Basic if statement
let age = 20;

if (age >= 18) {
    console.log("You are an adult");
}

// if-else
let temperature = 75;

if (temperature > 80) {
    console.log("It's hot outside");
} else {
    console.log("It's comfortable");
}

// if-else if-else
let score = 85;

if (score >= 90) {
    console.log("Grade: A - Excellent!");
} else if (score >= 80) {
    console.log("Grade: B - Great job!");
} else if (score >= 70) {
    console.log("Grade: C - Good");
} else if (score >= 60) {
    console.log("Grade: D - Needs improvement");
} else {
    console.log("Grade: F - Failed");
}

// Ternary operator
let canVote = age >= 18 ? "Yes, can vote" : "No, cannot vote";
console.log(canVote);

// Multiple conditions with logical operators
let hasTicket = true;
let isVIP = false;

if (hasTicket && age >= 18) {
    console.log("Entry allowed");
}

if (isVIP || hasTicket) {
    console.log("Welcome!");
}

// Nested conditionals
let time = 14;  // 2 PM
let isWeekend = false;

if (time < 12) {
    console.log("Good morning!");
} else {
    if (isWeekend) {
        console.log("Enjoy your weekend afternoon!");
    } else {
        console.log("Good afternoon! Back to work.");
    }
}

// Switch statement
let day = "Monday";

switch (day) {
    case "Monday":
        console.log("Start of work week");
        break;
    case "Friday":
        console.log("Almost weekend!");
        break;
    case "Saturday":
    case "Sunday":
        console.log("Weekend!");
        break;
    default:
        console.log("Regular weekday");
}