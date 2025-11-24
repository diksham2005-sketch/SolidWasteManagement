document.querySelectorAll('.card').forEach(card => {
card.addEventListener('click', () => {
    const wasteType = card.querySelector('h3').innerText;
    alert(`You clicked on ${wasteType}! Remember to sort your waste properly! 🌱`);
});
});
