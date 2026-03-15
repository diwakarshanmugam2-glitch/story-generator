document.addEventListener('DOMContentLoaded', () => {
    // UI Elements
    const generateBtn = document.getElementById('generateBtn');
    const userPrompt = document.getElementById('userPrompt');
    const btnText = generateBtn.querySelector('.btn-text');
    const loaderQuantum = generateBtn.querySelector('.loader-quantum');
    const resultsSection = document.getElementById('resultsSection');
    const storyOutput = document.getElementById('storyOutput');
    const promptOutput = document.getElementById('promptOutput');
    const chips = document.querySelectorAll('.premium-chip');
    const cards = document.querySelectorAll('.glass-card');

    // 1. Initialize Reveal Observer
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.reveal-up').forEach(el => revealObserver.observe(el));

    // 2. Initialize 3D Tilt Interaction
    cards.forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            
            const rotateX = (y - centerY) / 20;
            const rotateY = (centerX - x) / 20;
            
            card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
        });

        card.addEventListener('mouseleave', () => {
            card.style.transform = `perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)`;
        });
    });

    // 3. Handle Chip Interactions
    chips.forEach(chip => {
        chip.addEventListener('click', () => {
            userPrompt.value = chip.textContent;
            userPrompt.focus();
            // Subtle pulse on text area
            userPrompt.classList.add('pulse');
            setTimeout(() => userPrompt.classList.remove('pulse'), 1000);
        });
    });

    // 4. Advanced Generation Trigger
    generateBtn.addEventListener('click', async () => {
        const promptValue = userPrompt.value.trim();
        
        if (!promptValue) {
            triggerShake(userPrompt);
            return;
        }

        // Set Loading State
        toggleLoading(true);
        
        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: promptValue }),
            });

            if (!response.ok) throw new Error('Generation failed');

            const data = await response.json();
            displayResults(data.story, data.image_prompt);
            
        } catch (error) {
            console.error('Error:', error);
            showNotification('The creative engine is cooling down. Please try in a moment.', 'error');
        } finally {
            toggleLoading(false);
        }
    });

    // --- Helper Functions ---

    function toggleLoading(isLoading) {
        generateBtn.disabled = isLoading;
        btnText.style.display = isLoading ? 'none' : 'block';
        loaderQuantum.style.display = isLoading ? 'flex' : 'none';
        if (isLoading) {
            resultsSection.style.opacity = '0.5';
            resultsSection.style.filter = 'blur(10px)';
        } else {
            resultsSection.style.opacity = '1';
            resultsSection.style.filter = 'none';
        }
    }

    function displayResults(story, prompt) {
        resultsSection.style.display = 'grid';
        
        // Trigger reveals
        setTimeout(() => {
            resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
            document.querySelectorAll('#resultsSection .reveal-up').forEach(el => el.classList.add('active'));
        }, 100);

        // Reset and Type
        storyOutput.innerHTML = '';
        promptOutput.innerHTML = '';
        
        typeWriter(story, storyOutput, 15);
        promptOutput.textContent = prompt;
    }

    function typeWriter(text, element, speed) {
        let i = 0;
        function type() {
            if (i < text.length) {
                element.innerHTML += text.charAt(i);
                i++;
                setTimeout(type, speed);
            }
        }
        type();
    }

    function triggerShake(el) {
        el.style.borderColor = 'var(--accent-tertiary)';
        el.animate([
            { transform: 'translateX(0)' },
            { transform: 'translateX(-10px)' },
            { transform: 'translateX(10px)' },
            { transform: 'translateX(0)' }
        ], { duration: 300, iterations: 2 });
        setTimeout(() => el.style.borderColor = '', 1000);
    }

    function showNotification(msg, type) {
        alert(msg); // Simplified for this environment, could be a custom toast
    }

    // 5. Initialize Rain Effect
    function initRain() {
        const rainContainer = document.querySelector('.rain-container');
        if (!rainContainer) return;

        const dropCount = 100;
        for (let i = 0; i < dropCount; i++) {
            const drop = document.createElement('div');
            drop.className = 'drop';
            
            const left = Math.random() * 100;
            const duration = 0.5 + Math.random() * 1.5;
            const delay = Math.random() * 5;
            const opacity = 0.1 + Math.random() * 0.4;

            drop.style.left = `${left}%`;
            drop.style.animationDuration = `${duration}s`;
            drop.style.animationDelay = `${delay}s`;
            drop.style.opacity = opacity;

            rainContainer.appendChild(drop);
        }
    }
    initRain();

    // 6. Initialize Disco Effects
    function initDisco() {
        const discoContainer = document.querySelector('.disco-container');
        if (!discoContainer) return;

        // Generate moving light orbs
        for (let i = 0; i < 3; i++) {
            const light = document.createElement('div');
            light.className = 'disco-light';
            light.style.left = `${Math.random() * 80}%`;
            light.style.top = `${Math.random() * 80}%`;
            light.style.animationDelay = `${i * -2}s`;
            discoContainer.appendChild(light);
        }

        // Generate rotating beams
        for (let i = 0; i < 2; i++) {
            const beam = document.createElement('div');
            beam.className = 'disco-beam';
            beam.style.animationDuration = `${8 + i * 4}s`;
            beam.style.animationDelay = `${i * -5}s`;
            beam.style.opacity = '0.05';
            discoContainer.appendChild(beam);
        }
    }
    initDisco();
});

// Global copy function
function copyText(elementId) {
    const text = document.getElementById(elementId).textContent;
    navigator.clipboard.writeText(text).then(() => {
        showFeedback(event.currentTarget);
    });
}

function showFeedback(btn) {
    const originalHTML = btn.innerHTML;
    btn.innerHTML = '<i class="fas fa-check"></i> Copied!';
    btn.style.background = 'var(--accent-secondary)';
    btn.style.color = '#000';
    setTimeout(() => {
        btn.innerHTML = originalHTML;
        btn.style.background = '';
        btn.style.color = '';
    }, 2000);
}
