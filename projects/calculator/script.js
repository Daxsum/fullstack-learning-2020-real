// Calculator Implementation

class Calculator {
    constructor() {
        this.currentValue = '0';
        this.previousValue = '';
        this.operation = null;
        this.shouldResetScreen = false;
    }

    clear() {
        this.currentValue = '0';
        this.previousValue = '';
        this.operation = null;
    }

    delete() {
        this.currentValue = this.currentValue.slice(0, -1) || '0';
    }

    appendNumber(number) {
        if (this.shouldResetScreen) {
            this.currentValue = '';
            this.shouldResetScreen = false;
        }

        if (number === '.' && this.currentValue.includes('.')) return;

        if (this.currentValue === '0' && number !== '.') {
            this.currentValue = number;
        } else {
            this.currentValue += number;
        }
    }

    chooseOperation(operation) {
        if (this.currentValue === '') return;

        if (this.previousValue !== '') {
            this.calculate();
        }

        this.operation = operation;
        this.previousValue = this.currentValue;
        this.shouldResetScreen = true;
    }

    calculate() {
        let result;
        const prev = parseFloat(this.previousValue);
        const current = parseFloat(this.currentValue);

        if (isNaN(prev) || isNaN(current)) return;

        switch (this.operation) {
            case '+':
                result = prev + current;
                break;
            case '-':
                result = prev - current;
                break;
            case '*':
                result = prev * current;
                break;
            case '/':
                result = prev / current;
                break;
            default:
                return;
        }

        this.currentValue = result.toString();
        this.operation = null;
        this.previousValue = '';
    }

    getDisplay() {
        return this.currentValue;
    }
}

// Usage
const calc = new Calculator();
calc.appendNumber('5');
calc.chooseOperation('+');
calc.appendNumber('3');
calc.calculate();
console.log(calc.getDisplay()); // '8'
