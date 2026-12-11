/**
 * Utsav-Chronicle: Interactive Almanac Core JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    initDiyaUpvoting();
    initServingScaler();
    initLoreLogicToggles();
    initIngredientChecklist();
});

/**
 * Get Django CSRF Cookie Value
 */
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

/**
 * 1. Diya (Upvote) AJAX Functionality
 * Increments / decrements upvotes without page refresh.
 */
function initDiyaUpvoting() {
    const diyaButtons = document.querySelectorAll('.diya-btn');
    
    diyaButtons.forEach(btn => {
        btn.addEventListener('click', async (e) => {
            e.preventDefault();
            const capsuleId = btn.getAttribute('data-capsule-id');
            if (!capsuleId) return;

            const icon = btn.querySelector('.diya-icon');
            const countSpan = btn.querySelector('.diya-count');
            const csrftoken = getCookie('csrftoken');

            // Optimistic animation
            if (icon) {
                icon.classList.add('scale-125');
                setTimeout(() => icon.classList.remove('scale-125'), 300);
            }

            try {
                const response = await fetch(`/api/capsule/${capsuleId}/upvote/`, {
                    method: 'POST',
                    headers: {
                        'X-CSRFToken': csrftoken,
                        'Content-Type': 'application/json',
                    }
                });

                if (response.status === 401) {
                    showToast('Please sign in to light a Diya (appreciate this tradition).', 'warning');
                    setTimeout(() => {
                        window.location.href = `/login/?next=${encodeURIComponent(window.location.pathname)}`;
                    }, 1200);
                    return;
                }

                const data = await response.json();
                if (data.status === 'success') {
                    if (countSpan) {
                        countSpan.textContent = data.upvote_count;
                    }
                    if (data.upvoted) {
                        btn.classList.add('diya-active', 'bg-amber-100', 'text-amber-800', 'border-amber-400');
                        btn.classList.remove('bg-amber-50/70', 'text-stone-700', 'border-amber-200');
                        showToast(data.message, 'success');
                    } else {
                        btn.classList.remove('diya-active', 'bg-amber-100', 'text-amber-800', 'border-amber-400');
                        btn.classList.add('bg-amber-50/70', 'text-stone-700', 'border-amber-200');
                        showToast(data.message, 'info');
                    }
                } else {
                    showToast(data.message || 'Error recording Diya.', 'error');
                }
            } catch (err) {
                console.error('Diya upvote error:', err);
                showToast('Network error while lighting Diya.', 'error');
            }
        });
    });
}

/**
 * 2. Interactive Serving Size Scaler for Heirloom Recipes
 * Multiplies base quantities smoothly in real-time.
 */
function initServingScaler() {
    const scalerContainers = document.querySelectorAll('[data-serving-scaler]');
    if (!scalerContainers.length) return;

    scalerContainers.forEach(container => {
        const baseServing = parseFloat(container.getAttribute('data-base-serving')) || 4;
        let currentServing = baseServing;

        const servingDisplay = container.querySelector('.serving-number');
        const multiplierButtons = container.querySelectorAll('.multiplier-btn');
        const minusBtn = container.querySelector('.serving-minus');
        const plusBtn = container.querySelector('.serving-plus');
        const ingredientQuantities = container.querySelectorAll('.ingredient-qty');

        function updateQuantities(newServing) {
            if (newServing < 1) newServing = 1;
            if (newServing > 24) newServing = 24;
            currentServing = newServing;

            if (servingDisplay) {
                servingDisplay.textContent = currentServing;
            }

            const factor = currentServing / baseServing;

            ingredientQuantities.forEach(el => {
                const baseQty = parseFloat(el.getAttribute('data-base-qty'));
                if (!isNaN(baseQty)) {
                    const scaled = (baseQty * factor);
                    let formatted = scaled >= 10 ? Math.round(scaled) : scaled.toFixed(1);
                    if (formatted.endsWith('.0')) formatted = formatted.slice(0, -2);
                    
                    el.textContent = formatted;
                    el.classList.add('quantity-updated');
                    setTimeout(() => el.classList.remove('quantity-updated'), 350);
                }
            });

            // Update active state on multiplier buttons
            multiplierButtons.forEach(btn => {
                const targetFactor = parseFloat(btn.getAttribute('data-factor'));
                const btnServing = Math.round(baseServing * targetFactor);
                if (btnServing === currentServing) {
                    btn.classList.add('bg-amber-600', 'text-white', 'border-amber-700');
                    btn.classList.remove('bg-amber-50', 'text-amber-900', 'border-amber-200');
                } else {
                    btn.classList.remove('bg-amber-600', 'text-white', 'border-amber-700');
                    btn.classList.add('bg-amber-50', 'text-amber-900', 'border-amber-200');
                }
            });
        }

        multiplierButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const factor = parseFloat(btn.getAttribute('data-factor')) || 1;
                updateQuantities(Math.round(baseServing * factor));
            });
        });

        if (minusBtn) {
            minusBtn.addEventListener('click', () => updateQuantities(currentServing - 1));
        }
        if (plusBtn) {
            plusBtn.addEventListener('click', () => updateQuantities(currentServing + 1));
        }
    });
}

/**
 * 3. Lore vs Logic Dual-Perspective Switcher
 */
function initLoreLogicToggles() {
    // Individual Step Flip / Switch
    const ritualCards = document.querySelectorAll('.ritual-step-card');
    
    ritualCards.forEach(card => {
        const loreBtn = card.querySelector('.btn-show-lore');
        const logicBtn = card.querySelector('.btn-show-logic');
        const dualBtn = card.querySelector('.btn-show-dual');
        
        const loreSection = card.querySelector('.section-lore');
        const logicSection = card.querySelector('.section-logic');

        if (loreBtn && logicBtn && loreSection && logicSection) {
            loreBtn.addEventListener('click', () => {
                loreSection.classList.remove('hidden');
                logicSection.classList.add('hidden');
                setActiveTab(loreBtn, [logicBtn, dualBtn]);
            });

            logicBtn.addEventListener('click', () => {
                loreSection.classList.add('hidden');
                logicSection.classList.remove('hidden');
                setActiveTab(logicBtn, [loreBtn, dualBtn]);
            });

            if (dualBtn) {
                dualBtn.addEventListener('click', () => {
                    loreSection.classList.remove('hidden');
                    logicSection.classList.remove('hidden');
                    setActiveTab(dualBtn, [loreBtn, logicBtn]);
                });
            }
        }
    });

    // Global Mode Switcher across all steps on page
    const globalModeButtons = document.querySelectorAll('[data-global-perspective]');
    if (globalModeButtons.length) {
        globalModeButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                const mode = btn.getAttribute('data-global-perspective');
                
                globalModeButtons.forEach(b => {
                    b.classList.remove('bg-amber-600', 'text-white', 'shadow-sm');
                    b.classList.add('bg-amber-100/60', 'text-amber-900');
                });
                btn.classList.add('bg-amber-600', 'text-white', 'shadow-sm');
                btn.classList.remove('bg-amber-100/60', 'text-amber-900');

                document.querySelectorAll('.ritual-step-card').forEach(card => {
                    const loreSection = card.querySelector('.section-lore');
                    const logicSection = card.querySelector('.section-logic');
                    const loreBtn = card.querySelector('.btn-show-lore');
                    const logicBtn = card.querySelector('.btn-show-logic');
                    const dualBtn = card.querySelector('.btn-show-dual');

                    if (mode === 'lore') {
                        loreSection?.classList.remove('hidden');
                        logicSection?.classList.add('hidden');
                        if (loreBtn) setActiveTab(loreBtn, [logicBtn, dualBtn]);
                    } else if (mode === 'logic') {
                        loreSection?.classList.add('hidden');
                        logicSection?.classList.remove('hidden');
                        if (logicBtn) setActiveTab(logicBtn, [loreBtn, dualBtn]);
                    } else if (mode === 'dual') {
                        loreSection?.classList.remove('hidden');
                        logicSection?.classList.remove('hidden');
                        if (dualBtn) setActiveTab(dualBtn, [loreBtn, logicBtn]);
                    }
                });
            });
        });
    }

    function setActiveTab(active, others) {
        active.classList.add('bg-amber-600', 'text-white');
        active.classList.remove('bg-amber-50', 'text-stone-700');
        others.forEach(o => {
            if (o) {
                o.classList.remove('bg-amber-600', 'text-white');
                o.classList.add('bg-amber-50', 'text-stone-700');
            }
        });
    }
}

/**
 * 4. Interactive Ingredient Checklist
 */
function initIngredientChecklist() {
    const checkboxes = document.querySelectorAll('.ingredient-check');
    checkboxes.forEach(cb => {
        cb.addEventListener('change', () => {
            const label = cb.closest('li')?.querySelector('.ingredient-label');
            if (label) {
                if (cb.checked) {
                    label.classList.add('line-through', 'opacity-50', 'text-stone-400');
                } else {
                    label.classList.remove('line-through', 'opacity-50', 'text-stone-400');
                }
            }
        });
    });
}

/**
 * Toast Notification Helper
 */
function showToast(message, type = 'info') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none';
        document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    const colorStyles = {
        success: 'bg-emerald-900 border-emerald-500 text-emerald-100',
        warning: 'bg-amber-900 border-amber-500 text-amber-100',
        error: 'bg-rose-900 border-rose-500 text-rose-100',
        info: 'bg-indigo-950 border-amber-500/50 text-amber-100',
    };

    toast.className = `px-4 py-3 rounded-xl border shadow-xl text-sm font-medium transition-all duration-300 transform translate-y-4 opacity-0 pointer-events-auto flex items-center gap-2 ${colorStyles[type] || colorStyles.info}`;
    toast.innerHTML = `<span>🪔</span><span>${message}</span>`;
    container.appendChild(toast);

    requestAnimationFrame(() => {
        toast.classList.remove('translate-y-4', 'opacity-0');
    });

    setTimeout(() => {
        toast.classList.add('opacity-0', 'translate-y-2');
        setTimeout(() => toast.remove(), 300);
    }, 3500);
}
