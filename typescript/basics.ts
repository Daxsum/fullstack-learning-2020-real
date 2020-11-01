// TypeScript Basics - Static Typing for JavaScript

// Type Annotations
let username: string = "John Doe";
let age: number = 25;
let isActive: boolean = true;

// Arrays
let numbers: number[] = [1, 2, 3, 4, 5];
let names: string[] = ["John", "Jane", "Bob"];
let mixed: (string | number)[] = [1, "hello", 2, "world"];

// Tuples - Fixed length arrays with specific types
let person: [string, number, boolean] = ["John", 30, true];

// Objects
let user: { name: string; age: number; email?: string } = {
    name: "John Doe",
    age: 30
};

// Functions with type annotations
function add(a: number, b: number): number {
    return a + b;
}

function greet(name: string): string {
    return `Hello, ${name}!`;
}

// Arrow function
const multiply = (a: number, b: number): number => a * b;

// Optional parameters
function introduce(name: string, age?: number): string {
    if (age) {
        return `I'm ${name} and I'm ${age} years old`;
    }
    return `I'm ${name}`;
}

// Default parameters
function createUser(name: string, role: string = "user"): object {
    return { name, role };
}

// Interfaces
interface User {
    id: number;
    name: string;
    email: string;
    age?: number;  // Optional property
    readonly createdAt: Date;  // Read-only property
}

const newUser: User = {
    id: 1,
    name: "John Doe",
    email: "john@example.com",
    createdAt: new Date()
};

// Type Aliases
type ID = string | number;
type Status = "active" | "inactive" | "pending";

let userId: ID = 123;
let accountStatus: Status = "active";

// Union Types
function printId(id: string | number): void {
    console.log("ID:", id);
}

// Generics
function identity<T>(arg: T): T {
    return arg;
}

let output1 = identity<string>("Hello");
let output2 = identity<number>(42);

// Generic array function
function getFirstElement<T>(arr: T[]): T | undefined {
    return arr[0];
}

// Classes
class Animal {
    private name: string;
    protected age: number;
    public species: string;

    constructor(name: string, age: number, species: string) {
        this.name = name;
        this.age = age;
        this.species = species;
    }

    public makeSound(): void {
        console.log("Some sound");
    }

    public getName(): string {
        return this.name;
    }
}

class Dog extends Animal {
    constructor(name: string, age: number) {
        super(name, age, "Dog");
    }

    public makeSound(): void {
        console.log("Woof!");
    }

    public getAge(): number {
        return this.age;  // Can access protected property
    }
}

// Enums
enum UserRole {
    Admin = "ADMIN",
    User = "USER",
    Guest = "GUEST"
}

let currentRole: UserRole = UserRole.Admin;

console.log("TypeScript is awesome!");