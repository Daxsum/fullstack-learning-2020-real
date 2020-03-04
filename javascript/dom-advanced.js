// Advanced DOM Manipulation

// Create Elements Dynamically
function createCard(title, description) {
    const card = document.createElement('div');
    card.className = 'card';

    const cardTitle = document.createElement('h3');
    cardTitle.textContent = title;

    const cardDesc = document.createElement('p');
    cardDesc.textContent = description;

    const button = document.createElement('button');
    button.textContent = 'Learn More';
    button.addEventListener('click', () => {
        alert(`Learning about ${title}`);
    });

    card.appendChild(cardTitle);
    card.appendChild(cardDesc);
    card.appendChild(button);

    return card;
}

// Event Delegation
document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('container');

    container.addEventListener('click', (e) => {
        if (e.target.classList.contains('delete-btn')) {
            e.target.parentElement.remove();
        }
    });
});

// DOM Traversal
function highlightParent(element) {
    element.parentElement.style.backgroundColor = 'yellow';
}

function getNextSibling(element) {
    return element.nextElementSibling;
}

function getAllChildren(element) {
    return Array.from(element.children);
}

// IntersectionObserver for lazy loading
const images = document.querySelectorAll('img[data-src]');

const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.src = img.dataset.src;
            img.removeAttribute('data-src');
            observer.unobserve(img);
        }
    });
});

images.forEach(img => imageObserver.observe(img));

// LocalStorage
function saveToLocalStorage(key, value) {
    localStorage.setItem(key, JSON.stringify(value));
}

function getFromLocalStorage(key) {
    const item = localStorage.getItem(key);
    return item ? JSON.parse(item) : null;
}

// Example usage
saveToLocalStorage('user', { name: 'John', age: 30 });
const user = getFromLocalStorage('user');
console.log(user);
