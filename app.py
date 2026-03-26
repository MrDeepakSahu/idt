from flask import Flask, render_template_string, jsonify, request
import random
import webbrowser
import threading

app = Flask(__name__)

# --- MASTER DATA & LOGIC ---
AGENT_RESPONSES = {
    "Market Analyst": [
        "Velvet and silk textures are seeing a 40% surge in luxury retail interest.",
        "Architectural Minimalism is the dominant silhouette for the SS26 forecast.",
        "Neutral earth tones are outperforming vibrant palettes in executive briefings.",
        "Sustainable silk alternatives are the new standard for modern gala attire."
    ],
    "Inventory Strategist": [
        "Your digital wardrobe is currently optimized for temperate climate transitions.",
        "Recommendation: Acquire a tailored charcoal overcoat for arctic layering.",
        "Audit: Footwear collection is currently at 85% seasonal utilization.",
        "Note: Limited edition pieces have been successfully cataloged and treated."
    ],
    "Lead Stylist": [
        "Synthesizing a look that balances heritage vintage with avant-garde proportions.",
        "Focusing on high-contrast monochromatic layering for maximum visual impact.",
        "Prioritizing texture over pattern for enhanced situational performance.",
        "Proposed silhouette is optimized for both elegance and physical mobility."
    ]
}

FASHION_IMAGES = {
    "Clothing_Feminine": [
        "https://images.unsplash.com/photo-1539109132304-3518110dd629?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1581044777550-4cfa60707c03?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "Clothing_Masculine": [
        "https://images.unsplash.com/photo-1594932224828-b4b059b6f68d?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1617137984095-74e4e5e3613f?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "Shoes_Feminine": [
        "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "Shoes_Masculine": [
        "https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1638247025967-b4e38f787b76?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "Accessories": [
        "https://images.unsplash.com/photo-1523170335258-f5ed11844a49?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1524592094714-0f0654e20314?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=600&h=800&q=80"
    ],
    "Grooming": [
        "https://images.unsplash.com/photo-1541643600914-78b084683601?auto=format&fit=crop&w=600&h=800&q=80",
        "https://images.unsplash.com/photo-1556228720-195a672e8a03?auto=format&fit=crop&w=600&h=800&q=80"
    ]
}

DB = {
    "Clothing": {
        "Feminine": {
            "Executive Briefing": {"Minimalist": ["Silk Slip Skirt", "Oversized Blazer"], "Avant-garde": ["Power Suit with Cape", "Sculptural Shirt"], "Vintage": ["Tweed Jacket", "Pencil Skirt"], "Active Performance": ["Stretch Blazer", "Technical Trousers"], "Artisanal / Bohemian": ["Velvet Blazer", "Paisley Blouse"]},
            "Grand Gala": {"Minimalist": ["Satin Column Gown", "Sheer Wrap"], "Avant-garde": ["Metallic Mesh Dress", "Structured Bolero"], "Vintage": ["Lace Mermaid Gown", "Fur Stole"], "Active Performance": ["Scuba-fabric Gown", "Minimalist Trainers"], "Artisanal / Bohemian": ["Silk Chiffon Gown", "Beaded Cape"]},
            "Casual Soirée": {"Minimalist": ["Linen Wrap Dress", "Beige Cardigan"], "Avant-garde": ["Asymmetric Tunic", "Deconstructed Jeans"], "Vintage": ["High-waist Trousers", "Polka Dot Blouse"], "Active Performance": ["Tech-knit Joggers", "Cropped Hoodie"], "Artisanal / Bohemian": ["Floral Maxi Skirt", "Embroidered Vest"]},
            "Coastal Retreat": {"Minimalist": ["Cotton Kaftan", "Wide-leg Pants"], "Avant-garde": ["Geometric Swimsuit", "Mesh Cover-up"], "Vintage": ["Retro One-piece", "Straw Hat"], "Active Performance": ["UV-protect Rashguard", "Board Shorts"], "Artisanal / Bohemian": ["Crochet Cover-up", "Sarong"]},
            "Active Performance": {"Minimalist": ["Seamless Set", "Zip Jacket"], "Avant-garde": ["Holographic Leggings", "Neon Bra"], "Vintage": ["Color-block Tracksuit", "Headband"], "Active Performance": ["Compression Tights", "Performance Tank"], "Artisanal / Bohemian": ["Tie-dye Leggings", "Loose Yoga Top"]}
        },
        "Masculine": {
            "Executive Briefing": {"Minimalist": ["Unstructured Blazer", "Oxford Shirt"], "Avant-garde": ["Double-breasted Suit", "Bold Patterned Shirt"], "Vintage": ["Three-piece Tweed Suit", "Club Collar Shirt"], "Active Performance": ["Hybrid Suit Jacket", "Performance Shirt"], "Artisanal / Bohemian": ["Velvet Sportcoat", "Mandarin Collar Shirt"]},
            "Grand Gala": {"Minimalist": ["Midnight Blue Tuxedo", "White Shirt"], "Avant-garde": ["Brocade Dinner Jacket", "Leather Pants"], "Vintage": ["Velvet Smoking Jacket", "Bow Tie"], "Active Performance": ["Technical Fabric Tuxedo", "Designer Trainers"], "Artisanal / Bohemian": ["Embroidered Suit", "Silk Scarf"]},
            "Casual Soirée": {"Minimalist": ["Crewneck Sweater", "Slim Chinos"], "Avant-garde": ["Drop-crotch Pants", "Longline Tee"], "Vintage": ["Harrington Jacket", "Selvedge Denim"], "Active Performance": ["Tech Fleece Hoodie", "Knit Joggers"], "Artisanal / Bohemian": ["Patterned Cardigan", "Corduroy Pants"]},
            "Coastal Retreat": {"Minimalist": ["Linen Shirt", "Tailored Swim Shorts"], "Avant-garde": ["Graphic Print Kimono", "Mesh Shorts"], "Vintage": ["Retro Cabana Set", "Aviators"], "Active Performance": ["Performance Surf Tee", "Board Shorts"], "Artisanal / Bohemian": ["Batik Print Shirt", "Straw Fedora"]},
            "Active Performance": {"Minimalist": ["Tech-mesh Tee", "Running Shorts"], "Avant-garde": ["Reflective Windbreaker", "Compression Tights"], "Vintage": ["Retro Varsity Jacket", "Sweatpants"], "Active Performance": ["Muscle Tank", "Lifting Shorts"], "Artisanal / Bohemian": ["Loose Cotton Tee", "Harem Joggers"]}
        }
    },
    "Shoes": {
        "Feminine": {"Minimalist": "Leather Mules", "Avant-garde": "Platform Platforms", "Vintage": "Mary Janes", "Active Performance": "Knit Trainers", "Artisanal / Bohemian": "Gladiator Sandals"},
        "Masculine": {"Minimalist": "Clean White Sneakers", "Avant-garde": "Combat Boots", "Vintage": "Brogues", "Active Performance": "Running Shoes", "Artisanal / Bohemian": "Espadrilles"}
    },
    "Accessories": {
        "Minimalist": "Titanium Watch", "Avant-garde": "Geometric Eyewear", "Vintage": "Heritage Timepiece", "Active Performance": "Smart Fitness Band", "Artisanal / Bohemian": "Handcrafted Jewelry"
    }
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AutoGen Wardrobe Wizard | Luxury MultiAgent Ecosystem</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Inter:wght@200;300;400;600&display=swap" rel="stylesheet">
    <style>
        :root { --brand-gold: #C5A059; --brand-black: #0F0F0F; }
        body { font-family: 'Inter', sans-serif; background-color: #fcfcfc; color: #1a1a1a; scroll-behavior: smooth; }
        h1, h2, h3, h4 { font-family: 'Playfair Display', serif; font-style: italic; }
        .luxury-card { background: white; border: 1px solid #eee; transition: all 0.5s cubic-bezier(0.2, 1, 0.2, 1); }
        .luxury-card:hover { border-color: var(--brand-gold); transform: translateY(-8px); }
        .btn-luxury { background: var(--brand-black); color: white; transition: all 0.3s ease; border: 1px solid var(--brand-black); }
        .btn-luxury:hover { background: transparent; color: var(--brand-black); }
        .gradient-gold { background: linear-gradient(135deg, #C5A059, #8E6E36); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .category-label { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.2em; color: var(--brand-gold); font-weight: 700; }
        .img-container { aspect-ratio: 3/4; overflow: hidden; border-radius: 2px; background: #f9f9f9; }
        .img-container img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.7s ease; }
        .img-container:hover img { transform: scale(1.1); }
        .fade-in { animation: fadeIn 1s ease forwards; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
    </style>
</head>
<body class="min-h-screen">
    <!-- Navigation -->
    <nav class="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-100">
        <div class="max-w-7xl mx-auto px-8 h-24 flex items-center justify-between">
            <div class="flex items-center space-x-3">
                <div class="w-10 h-10 bg-black flex items-center justify-center">
                    <span class="text-white font-serif italic text-lg">W</span>
                </div>
                <span class="font-bold text-xl tracking-tighter uppercase">Wardrobe Wizard</span>
            </div>
            <div class="hidden md:flex items-center space-x-12 text-[10px] font-bold uppercase tracking-widest text-gray-400">
                <a href="#agents" class="hover:text-black transition">The Council</a>
                <a href="#outfit" class="hover:text-black transition">Synthesis</a>
                <button class="btn-luxury px-6 py-3">Bespoke Access</button>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section class="relative pt-32 pb-48 overflow-hidden bg-[#fafafa]">
        <div class="max-w-7xl mx-auto px-8 relative text-center">
            <div class="max-w-4xl mx-auto">
                <span class="category-label mb-6 block fade-in" style="animation-delay: 0.2s">Estd. 2026 | High-Intelligence Curation</span>
                <h1 class="text-7xl md:text-8xl font-bold leading-tight mb-12 fade-in" style="animation-delay: 0.4s">
                    The Future is <br/>
                    <span class="gradient-gold">Tailored Intelligence</span>
                </h1>
                <p class="text-xl text-gray-500 mb-16 leading-relaxed max-w-2xl mx-auto font-light fade-in" style="animation-delay: 0.6s">
                    AutoGen Wardrobe Wizard is a multi-agent neural ecosystem designed for the modern connoisseur. 
                    Experience the intersection of luxury craftsmanship and artificial intelligence.
                </p>
                <div class="flex flex-col sm:flex-row justify-center space-y-4 sm:space-y-0 sm:space-x-6 fade-in" style="animation-delay: 0.8s">
                    <a href="#outfit" class="btn-luxury px-10 py-5 rounded-sm font-semibold tracking-widest text-xs uppercase">Begin Consultation</a>
                    <button class="border border-gray-200 bg-white px-10 py-5 rounded-sm font-semibold tracking-widest text-xs uppercase hover:border-black transition">The Methodology</button>
                </div>
            </div>
        </div>
    </section>

    <!-- Agents Grid -->
    <section id="agents" class="py-32 bg-white">
        <div class="max-w-7xl mx-auto px-8">
            <div class="text-center mb-24">
                <h2 class="text-5xl font-bold mb-6 italic">The Collaborative Council</h2>
                <p class="text-gray-400 max-w-xl mx-auto font-light">A triad of specialized neural agents working in perfect synchronicity to define your personal aesthetic.</p>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-16">
                <div class="luxury-card p-10 space-y-8">
                    <span class="category-label">Intelligence Unit 01</span>
                    <h3 class="text-3xl font-bold">Market Analyst</h3>
                    <p class="text-gray-500 leading-relaxed font-light text-sm">Synthesizes real-time data from global runways and retail indices to ensure your wardrobe remains ahead of the zeitgeist.</p>
                </div>
                <div class="luxury-card p-10 space-y-8">
                    <span class="category-label">Intelligence Unit 02</span>
                    <h3 class="text-3xl font-bold">Inventory Strategist</h3>
                    <p class="text-gray-500 leading-relaxed font-light text-sm">A digital concierge for your collection. Optimizes garment longevity and identifies strategic acquisitions to complete your silhouette.</p>
                </div>
                <div class="luxury-card p-10 space-y-8 border-black">
                    <span class="category-label">Intelligence Unit 03</span>
                    <h3 class="text-3xl font-bold">Lead Stylist</h3>
                    <p class="text-gray-500 leading-relaxed font-light text-sm">The creative architect. Curates bespoke ensembles that harmonize occasion, climate, and your unique physiological profile.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Outfit Generator Section -->
    <section id="outfit" class="py-32 bg-[#fafafa]">
        <div class="max-w-6xl mx-auto px-8 bg-white p-16 border border-gray-100 shadow-sm">
            <div class="mb-16">
                <span class="category-label mb-4 block">Bespoke Curation</span>
                <h2 class="text-5xl font-bold mb-6 italic">Neural Styling Interface</h2>
                <p class="text-gray-400 font-light">Enter your parameters for a collaborative agent consultation.</p>
            </div>
            
            <div class="grid grid-cols-1 md:grid-cols-3 gap-12 mb-12">
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Gender Profile</label>
                    <select id="gender" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Feminine">Feminine</option>
                        <option value="Masculine">Masculine</option>
                        <option value="Unisex">Unisex / Neutral</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Occasion Context</label>
                    <select id="occasion" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Executive Briefing">Executive Briefing</option>
                        <option value="Grand Gala">Grand Gala</option>
                        <option value="Casual Soirée">Casual Soirée</option>
                        <option value="Coastal Retreat">Coastal Retreat</option>
                        <option value="Active Performance">Active Performance</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Climate Forecast</label>
                    <select id="weather" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Temperate">Temperate</option>
                        <option value="High Solar">High Solar</option>
                        <option value="Arctic/Cold">Arctic/Cold</option>
                        <option value="Precipitation">Precipitation</option>
                    </select>
                </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-12 mb-16">
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Aesthetic Style</label>
                    <select id="style-pref" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Minimalist">Minimalist / Essential</option>
                        <option value="Avant-garde">Avant-garde / Bold</option>
                        <option value="Vintage">Heritage / Vintage</option>
                        <option value="Active Performance">Performance / Athleisure</option>
                        <option value="Artisanal / Bohemian">Artisanal / Bohemian</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Anchor Piece (Optional)</label>
                    <input type="text" id="specific-piece" placeholder="Enter a signature garment..." class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                </div>
            </div>

            <button onclick="generateOutfit()" id="synthesis-btn" class="btn-luxury w-full py-6 tracking-[0.3em] text-[10px] uppercase font-bold">Initiate Synthesis</button>

            <!-- Results Section -->
            <div id="outfit-result" class="mt-24 hidden space-y-20">
                <div class="grid grid-cols-1 lg:grid-cols-3 gap-16">
                    <div class="lg:col-span-2 space-y-16">
                        <div class="border-b border-gray-100 pb-10">
                            <h4 class="text-4xl font-bold mb-6">Curated Ensemble</h4>
                            <p id="outfit-text" class="text-lg text-gray-500 leading-relaxed font-light italic"></p>
                        </div>
                        <div id="categories-container" class="space-y-16"></div>
                    </div>
                    <div class="space-y-16">
                        <div class="p-10 bg-gray-50 border border-gray-100 rounded-sm">
                            <h5 class="category-label mb-8">Neural Reasoning Log</h5>
                            <div id="reasoning-log" class="space-y-6"></div>
                        </div>
                        <div class="p-10 bg-white border border-gray-100 rounded-sm shadow-sm">
                            <h5 class="category-label mb-8">Performance Index</h5>
                            <canvas id="metricsChart" height="300"></canvas>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="py-20 border-t border-gray-100 bg-white">
        <div class="max-w-7xl mx-auto px-8 flex flex-col md:flex-row justify-between items-center text-gray-400 text-[10px] font-bold uppercase tracking-widest">
            <p>&copy; 2026 AutoGen Wardrobe Wizard. All rights reserved.</p>
            <div class="flex space-x-8 mt-6 md:mt-0">
                <a href="#" class="hover:text-black transition">Privacy</a>
                <a href="#" class="hover:text-black transition">Terms</a>
                <a href="#" class="hover:text-black transition">Contact</a>
            </div>
        </div>
    </footer>

    <script>
        let metricsChart = null;

        async function generateOutfit() {
            const btn = document.getElementById('synthesis-btn');
            const resultDiv = document.getElementById('outfit-result');
            const container = document.getElementById('categories-container');
            const logDiv = document.getElementById('reasoning-log');
            
            btn.innerHTML = "Synthesizing...";
            btn.disabled = true;
            
            const payload = {
                gender: document.getElementById('gender').value,
                occasion: document.getElementById('occasion').value,
                style: document.getElementById('style-pref').value,
                weather: document.getElementById('weather').value,
                specificPiece: document.getElementById('specific-piece').value
            };

            try {
                const response = await fetch('/api/outfit-suggest', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = await response.json();
                
                resultDiv.classList.remove('hidden');
                document.getElementById('outfit-text').textContent = data.suggestion;
                container.innerHTML = '';
                logDiv.innerHTML = '';
                
                // Scroll to result
                resultDiv.scrollIntoView({ behavior: 'smooth' });

                // Render Reasoning
                data.reasoning.forEach((step, i) => {
                    setTimeout(() => {
                        const div = document.createElement('div');
                        div.className = 'fade-in border-l border-gray-200 pl-6 py-1';
                        div.innerHTML = `<span class="category-label text-[9px] mb-2 block">${step.agent}</span><p class="text-xs text-gray-500 font-light leading-relaxed">${step.thought}</p>`;
                        logDiv.appendChild(div);
                    }, i * 400);
                });

                // Render Categories
                Object.entries(data.categories).forEach(([name, items], i) => {
                    setTimeout(() => {
                        const section = document.createElement('div');
                        section.className = 'fade-in space-y-8';
                        section.innerHTML = `
                            <h5 class="category-label border-b border-gray-100 pb-4">${name}</h5>
                            <div class="grid grid-cols-2 gap-10">
                                ${items.map(item => `
                                    <div class="space-y-4 group">
                                        <div class="img-container">
                                            <img src="${item.image}" alt="${item.name}">
                                        </div>
                                        <p class="text-xs font-bold uppercase tracking-widest text-gray-800">${item.name}</p>
                                    </div>
                                `).join('')}
                            </div>
                        `;
                        container.appendChild(section);
                    }, (i + 1) * 600);
                });

                // Render Chart
                if (metricsChart) metricsChart.destroy();
                setTimeout(() => {
                    const ctx = document.getElementById('metricsChart').getContext('2d');
                    metricsChart = new Chart(ctx, {
                        type: 'radar',
                        data: {
                            labels: Object.keys(data.metrics),
                            datasets: [{
                                data: Object.values(data.metrics),
                                backgroundColor: 'rgba(197, 160, 89, 0.1)',
                                borderColor: '#C5A059',
                                borderWidth: 1,
                                pointRadius: 0
                            }]
                        },
                        options: {
                            scales: { r: { min: 0, max: 100, ticks: { display: false }, grid: { color: '#f0f0f0' }, angleLines: { color: '#f0f0f0' } } },
                            plugins: { legend: { display: false } }
                        }
                    });
                }, 1000);

            } catch (error) {
                console.error(error);
            } finally {
                btn.innerHTML = "Initiate Synthesis";
                btn.disabled = false;
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/outfit-suggest', methods=['POST'])
def suggest_outfit():
    data = request.json
    gender = data.get('gender', 'Feminine')
    occasion = data.get('occasion', 'Executive Briefing')
    style = data.get('style', 'Minimalist')
    weather = data.get('weather', 'Temperate')
    specific_piece = data.get('specificPiece', '').strip()
    
    current_gender = "Masculine" if gender == "Masculine" else "Feminine"
    
    # Logic
    reasoning = [
        {"agent": "Market Analyst", "thought": f"Cross-referencing global indices for '{style}' aesthetics in '{occasion}' settings."},
        {"agent": "Inventory Strategist", "thought": f"Validating item compatibility for {gender.lower()} silhouettes in {weather.lower()} conditions."},
        {"agent": "Lead Stylist", "thought": f"Synthesizing high-fashion ensemble with optimized {weather.lower()} performance."}
    ]

    # Item Selection
    clothing_items = DB["Clothing"].get(current_gender, {}).get(occasion, {}).get(style, ["Essential Silhouette", "Refined Piece"])
    if weather == "Arctic/Cold":
        clothing_items = [f"Insulated {item}" for item in clothing_items]
    
    clothing_imgs = FASHION_IMAGES[f"Clothing_{current_gender}"]
    shoe_imgs = FASHION_IMAGES[f"Shoes_{current_gender}"]
    
    resp_categories = {
        "Primary Silhouette": [{"name": item, "image": clothing_imgs[i % len(clothing_imgs)]} for i, item in enumerate(clothing_items)],
        "Footwear & Accents": [
            {"name": DB["Shoes"].get(current_gender, {}).get(style, "Luxury Footwear"), "image": random.choice(shoe_imgs)},
            {"name": DB["Accessories"].get(style, "Heritage Timepiece"), "image": random.choice(FASHION_IMAGES["Accessories"])}
        ],
        "Grooming & Scent": [{"name": "Signature Scent", "image": random.choice(FASHION_IMAGES["Grooming"])}]
    }

    if specific_piece:
        resp_categories["Primary Silhouette"].insert(0, {"name": specific_piece, "image": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?auto=format&fit=crop&w=600&h=800&q=80"})

    metrics = {"Elegance": 95, "Comfort": 85, "Trend": 90, "Versatility": 80}
    if style == "Active Performance": metrics = {"Elegance": 60, "Comfort": 100, "Trend": 85, "Versatility": 95}

    suggestion = f"Our agents have synthesized a bespoke {style.lower()} look for your {occasion.lower()} in {weather.lower()} weather. The selection prioritizes visual harmony and SITUATIONAL PERFORMANCE."

    return jsonify({
        "suggestion": suggestion,
        "categories": resp_categories,
        "reasoning": reasoning,
        "metrics": metrics,
        "status": "success"
    })

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == '__main__':
    print("-" * 50)
    print("Wardrobe Wizard Web Page is starting...")
    print("-" * 50)
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True, port=5000, use_reloader=False)
