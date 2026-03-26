from flask import Flask, render_template_string, jsonify, request
import random
import webbrowser
import threading

app = Flask(__name__)

# Single-file HTML template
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
        body { font-family: 'Inter', sans-serif; background-color: #fcfcfc; color: #1a1a1a; letter-spacing: -0.01em; }
        h1, h2, h3, h4 { font-family: 'Playfair Display', serif; font-style: italic; }
        .luxury-card { background: white; border: 1px solid #eee; transition: all 0.5s cubic-bezier(0.2, 1, 0.2, 1); }
        .luxury-card:hover { border-color: var(--brand-gold); transform: translateY(-8px); }
        .btn-luxury { background: var(--brand-black); color: white; transition: all 0.3s ease; border: 1px solid var(--brand-black); }
        .btn-luxury:hover { background: transparent; color: var(--brand-black); }
        .gradient-gold { background: linear-gradient(135deg, #C5A059, #8E6E36); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .category-label { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.2em; color: var(--brand-gold); font-weight: 700; }
    </style>
</head>
<body class="min-h-screen">
    <!-- Navigation -->
    <nav class="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-100">
        <div class="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
            <div class="flex items-center space-x-2">
                <div class="w-8 h-8 bg-indigo-600 rounded-full flex items-center justify-center">
                    <span class="text-white font-bold text-sm">WW</span>
                </div>
                <span class="font-bold text-xl tracking-tight">Wardrobe Wizard</span>
            </div>
            <div class="hidden md:flex items-center space-x-8 text-sm font-medium text-gray-600">
                <a href="#agents" class="hover:text-indigo-600 transition">Agents</a>
                <a href="#outfit" class="hover:text-indigo-600 transition">Outfit Generator</a>
                <a href="#trends" class="hover:text-indigo-600 transition">Fashion Trends</a>
                <button class="bg-indigo-600 text-white px-5 py-2.5 rounded-full hover:bg-indigo-700 transition shadow-lg shadow-indigo-200">Get Started</button>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section class="relative pt-32 pb-48 overflow-hidden bg-[#fafafa]">
        <div class="max-w-7xl mx-auto px-6 relative text-center">
            <div class="max-w-4xl mx-auto">
                <span class="category-label mb-6 block">Estd. 2026 | Future of Fashion</span>
                <h1 class="text-7xl md:text-8xl font-bold leading-tight mb-12">
                    The Future is <br/>
                    <span class="gradient-gold">Tailored Intelligence</span>
                </h1>
                <p class="text-xl text-gray-500 mb-16 leading-relaxed max-w-2xl mx-auto font-light">
                    AutoGen Wardrobe Wizard is a multi-agent neural ecosystem designed for the modern connoisseur. 
                    Experience the intersection of luxury craftsmanship and artificial intelligence.
                </p>
                <div class="flex flex-col sm:flex-row justify-center space-y-4 sm:space-y-0 sm:space-x-6">
                    <button class="btn-luxury px-10 py-5 rounded-sm font-semibold tracking-widest text-xs uppercase">Begin Consultation</button>
                    <button class="border border-gray-200 bg-white px-10 py-5 rounded-sm font-semibold tracking-widest text-xs uppercase hover:border-black transition">Explore the Agents</button>
                </div>
            </div>
        </div>
        <!-- Decorative Elements -->
        <div class="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full opacity-[0.03] pointer-events-none">
            <svg class="w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
                <path d="M0 100 L100 0" stroke="black" stroke-width="0.1" />
                <path d="M0 0 L100 100" stroke="black" stroke-width="0.1" />
            </svg>
        </div>
    </section>

    <!-- Agents Grid -->
    <section id="agents" class="py-32 bg-white">
        <div class="max-w-7xl mx-auto px-6">
            <div class="text-center mb-24">
                <h2 class="text-5xl font-bold mb-6 italic">The Collaborative Council</h2>
                <p class="text-gray-400 max-w-xl mx-auto font-light">A triad of specialized neural agents working in perfect synchronicity to define your personal aesthetic.</p>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-16">
                <!-- Market Analyst -->
                <div class="luxury-card p-10 rounded-sm space-y-8">
                    <span class="category-label">Intelligence Unit 01</span>
                    <h3 class="text-3xl font-bold">Market Analyst</h3>
                    <p class="text-gray-500 leading-relaxed font-light">Synthesizes real-time data from global runways and luxury retail indices to ensure your wardrobe remains ahead of the zeitgeist.</p>
                    <div id="market-insight" class="text-xs font-medium text-gray-600 bg-gray-50 p-4 rounded-sm hidden italic border-l-2 border-gray-200"></div>
                    <button onclick="getInsight('market')" class="text-[10px] tracking-[0.2em] font-bold uppercase hover:text-[#C5A059] transition">Consult Analyst</button>
                </div>

                <!-- Inventory Strategist -->
                <div class="luxury-card p-10 rounded-sm space-y-8">
                    <span class="category-label">Intelligence Unit 02</span>
                    <h3 class="text-3xl font-bold">Inventory Strategist</h3>
                    <p class="text-gray-500 leading-relaxed font-light">A digital concierge for your collection. Optimizes garment longevity and identifies strategic acquisitions to complete your silhouette.</p>
                    <div id="inventory-insight" class="text-xs font-medium text-gray-600 bg-gray-50 p-4 rounded-sm hidden italic border-l-2 border-gray-200"></div>
                    <button onclick="getInsight('inventory')" class="text-[10px] tracking-[0.2em] font-bold uppercase hover:text-[#C5A059] transition">Audit Collection</button>
                </div>

                <!-- Lead Stylist -->
                <div class="luxury-card p-10 rounded-sm space-y-8 border-black">
                    <span class="category-label">Intelligence Unit 03</span>
                    <h3 class="text-3xl font-bold">Lead Stylist</h3>
                    <p class="text-gray-500 leading-relaxed font-light">The creative architect. Curates bespoke ensembles that harmonize occasion, climate, and your unique physiological profile.</p>
                    <div id="stylist-insight" class="text-xs font-medium text-gray-600 bg-gray-50 p-4 rounded-sm hidden italic border-l-2 border-gray-200"></div>
                    <button onclick="getInsight('stylist')" class="text-[10px] tracking-[0.2em] font-bold uppercase hover:text-[#C5A059] transition">Request Curation</button>
                </div>
            </div>
        </div>
    </section>

    <!-- Outfit Generator Section -->
    <section id="outfit" class="py-32 bg-[#fafafa]">
        <div class="max-w-6xl mx-auto px-6 bg-white p-16 border border-gray-100 shadow-sm">
            <div class="mb-16">
                <span class="category-label mb-4 block">Bespoke Curation</span>
                <h2 class="text-5xl font-bold mb-6 italic">Neural Styling Interface</h2>
                <p class="text-gray-400 font-light">Enter your parameters for a collaborative agent consultation.</p>
            </div>
            
            <div class="grid grid-cols-1 md:grid-cols-3 gap-12 mb-12">
                <!-- Selectors -->
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Gender Profile</label>
                    <select id="gender" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Unisex">Unisex / Neutral</option>
                        <option value="Masculine">Masculine</option>
                        <option value="Feminine">Feminine</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Occasion Context</label>
                    <select id="occasion" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Casual Coffee">Casual Soirée</option>
                        <option value="Business Meeting">Executive Briefing</option>
                        <option value="Elegant Gala">Grand Gala</option>
                        <option value="Beach Day">Coastal Retreat</option>
                        <option value="Gym/Workout">Active Performance</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Climate Forecast</label>
                    <select id="weather" class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                        <option value="Mild">Temperate</option>
                        <option value="Sunny">High Solar</option>
                        <option value="Cold">Arctic/Cold</option>
                        <option value="Rainy">Precipitation</option>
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
                        <option value="Athleisure">Performance / Athleisure</option>
                        <option value="Bohemian">Artisanal / Bohemian</option>
                    </select>
                </div>
                <div class="space-y-2">
                    <label class="category-label text-[10px]">Anchor Piece (Optional)</label>
                    <input type="text" id="specific-piece" placeholder="Enter a signature garment..." class="w-full bg-gray-50 border-b border-gray-200 p-4 focus:border-black transition outline-none text-sm">
                </div>
            </div>

            <button onclick="generateOutfit()" class="btn-luxury w-full py-6 tracking-[0.3em] text-xs uppercase font-bold">Initiate Synthesis</button>

            <div id="outfit-result" class="mt-16 hidden space-y-16">
                <!-- Recommendations Grid -->
                <div class="grid grid-cols-1 lg:grid-cols-3 gap-12">
                    <!-- Left: Categorized Recommendation -->
                    <div class="lg:col-span-2 space-y-12">
                        <div class="border-b border-gray-100 pb-8">
                            <h4 class="text-3xl font-bold mb-4">Curated Ensemble</h4>
                            <p id="outfit-text" class="text-lg text-gray-600 leading-relaxed"></p>
                        </div>

                        <!-- Categorized Sections -->
                        <div id="categories-container" class="space-y-12">
                            <!-- Categories will be injected here -->
                        </div>
                    </div>

                    <!-- Right: Analytics & Reasoning -->
                    <div class="space-y-12">
                        <!-- Reasoning Log -->
                        <div class="p-8 bg-gray-50 rounded-2xl border border-gray-100">
                            <h5 class="category-label mb-6">Agent Reasoning Log</h5>
                            <div id="reasoning-log" class="space-y-4"></div>
                        </div>

                        <!-- Style Analytics Graph -->
                        <div class="p-8 bg-white rounded-2xl border border-gray-100 shadow-sm">
                            <h5 class="category-label mb-6">Style Performance Index</h5>
                            <canvas id="metricsChart" height="250"></canvas>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="py-12 border-t border-gray-100 bg-white">
        <div class="max-w-7xl mx-auto px-6 text-center text-gray-500">
            <p>&copy; 2026 AutoGen Wardrobe Wizard. Empowering Style with MultiAgent Systems.</p>
        </div>
    </footer>

    <script>
        let metricsChart = null;

        async function getInsight(agentType) {
            const insightDiv = document.getElementById(`${agentType}-insight`);
            insightDiv.classList.remove('hidden');
            insightDiv.textContent = 'Consulting database...';
            
            try {
                const response = await fetch(`/api/agent/${agentType}`);
                const data = await response.json();
                insightDiv.textContent = data.message;
            } catch (error) {
                insightDiv.textContent = 'Intelligence unit offline.';
            }
        }

        async function generateOutfit() {
            const gender = document.getElementById('gender').value;
            const occasion = document.getElementById('occasion').value;
            const style = document.getElementById('style-pref').value;
            const weather = document.getElementById('weather').value;
            const specificPiece = document.getElementById('specific-piece').value;
            const resultDiv = document.getElementById('outfit-result');
            const resultText = document.getElementById('outfit-text');
            
            resultDiv.classList.remove('hidden');
            resultText.innerHTML = '<span class="animate-pulse">Synthesizing Luxury Selection...</span>';
            document.getElementById('categories-container').innerHTML = '';
            document.getElementById('reasoning-log').innerHTML = '';
            
            try {
                const response = await fetch('/api/outfit-suggest', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ gender, occasion, style, weather, specificPiece })
                });
                const data = await response.json();
                resultText.textContent = data.suggestion;
                
                // Render Reasoning Log
                const logDiv = document.getElementById('reasoning-log');
                data.reasoning.forEach((step, index) => {
                    setTimeout(() => {
                        const stepDiv = document.createElement('div');
                        stepDiv.className = 'text-xs border-l-2 border-gray-200 pl-4 py-1';
                        stepDiv.innerHTML = `<span class="category-label text-[10px] block mb-1">${step.agent}</span><span class="text-gray-600">${step.thought}</span>`;
                        logDiv.appendChild(stepDiv);
                    }, index * 400);
                });

                // Render Categorized Recommendations
                const container = document.getElementById('categories-container');
                Object.entries(data.categories).forEach(([category, items], catIndex) => {
                    if (items.length === 0) return;
                    
                    const catSection = document.createElement('div');
                    catSection.className = 'space-y-6 opacity-0 translate-y-4 transition-all duration-700';
                    catSection.innerHTML = `
                        <h5 class="category-label border-b border-gray-100 pb-2">${category}</h5>
                        <div class="grid grid-cols-2 md:grid-cols-3 gap-6">
                            ${items.map(item => `
                                <div class="space-y-3 group cursor-pointer">
                                    <div class="aspect-[3/4] overflow-hidden bg-gray-100 rounded-sm">
                                        <img src="${item.image}" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700" />
                                    </div>
                                    <p class="text-sm font-medium text-gray-800 tracking-tight">${item.name}</p>
                                </div>
                            `).join('')}
                        </div>
                    `;
                    container.appendChild(catSection);
                    setTimeout(() => {
                        catSection.classList.remove('opacity-0', 'translate-y-4');
                    }, (catIndex + 1) * 600);
                });

                // Render Analytics Chart
                if (metricsChart) metricsChart.destroy();
                const ctx = document.getElementById('metricsChart').getContext('2d');
                metricsChart = new Chart(ctx, {
                    type: 'radar',
                    data: {
                        labels: Object.keys(data.metrics),
                        datasets: [{
                            label: 'Style Index',
                            data: Object.values(data.metrics),
                            backgroundColor: 'rgba(197, 160, 89, 0.2)',
                            borderColor: '#C5A059',
                            pointBackgroundColor: '#C5A059',
                            borderWidth: 1
                        }]
                    },
                    options: {
                        scales: { r: { min: 0, max: 100, ticks: { display: false } } },
                        plugins: { legend: { display: false } }
                    }
                });

            } catch (error) {
                console.error(error);
                resultText.textContent = 'Service unavailable. Please reconnect to the fashion matrix.';
            }
        }
    </script>
</body>
</html>
"""

# Simulated Agents responses
AGENT_RESPONSES = {
    "market": [
        "Market Alert: Velvet textures are seeing a 40% surge in luxury retail interest this week.",
        "Trend Insight: The 'Quiet Luxury' movement is evolving into 'Architectural Minimalism'.",
        "Analysis: Sustainable silk alternatives are now the preferred choice for eco-conscious galas.",
        "Data Point: Neutral earth tones are dominating the Spring/Summer 2026 forecast."
    ],
    "inventory": [
        "Strategy: Your digital wardrobe is currently optimized for temperate climates.",
        "Optimization: We recommend acquiring a tailored charcoal overcoat to complete your winter silhouette.",
        "Logistics: Your limited-edition leather boots have been successfully cataloged and treated.",
        "Audit: Inventory capacity is healthy. Sufficient space remains for upcoming seasonal transitions."
    ],
    "stylist": [
        "Curation: For the upcoming briefing, I suggest focusing on high-contrast monochromatic layering.",
        "Design: We've synthesized a look that balances vintage heritage with avant-garde proportions.",
        "Insight: Choosing textures over patterns will enhance the professional gravity of this ensemble.",
        "Note: The proposed silhouette is designed to provide maximum mobility without compromising elegance."
    ]
}

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/agent/<agent_type>', methods=['GET'])
def get_agent_insight(agent_type):
    # Map new agent names to internal keys
    mapping = {"market": "market", "inventory": "inventory", "stylist": "stylist"}
    key = mapping.get(agent_type.lower())
    if key in AGENT_RESPONSES:
        insight = random.choice(AGENT_RESPONSES[key])
        return jsonify({
            "agent": agent_type.capitalize(),
            "message": insight,
            "status": "success"
        })
    return jsonify({"status": "error", "message": "Agent not found"}), 404

@app.route('/api/outfit-suggest', methods=['POST'])
def suggest_outfit():
    data = request.json
    gender = data.get('gender', 'Unisex')
    occasion = data.get('occasion', 'Casual Coffee')
    style = data.get('style', 'Minimalist')
    weather = data.get('weather', 'Mild')
    specific_piece = data.get('specificPiece', '').strip()
    
    # Reasoning chain simulation
    reasoning = [
        {"agent": "Market Analyst", "thought": f"Analyzing '{style}' trend vectors for '{occasion}' contexts."},
        {"agent": "Inventory Strategist", "thought": f"Retrieving {gender.lower()} pieces suitable for {weather.lower()} conditions."},
        {"agent": "Lead Stylist", "thought": f"Orchestrating ensemble with situational {weather.lower()} optimizations."}
    ]

    # Advanced Dynamic Item Database
    DB = {
        "Clothing": {
            "Feminine": {
                "Casual Coffee": {"Minimalist": ["Linen Wrap Dress", "Beige Cardigan"], "Avant-garde": ["Asymmetric Tunic", "Deconstructed Jeans"], "Vintage": ["High-waist Trousers", "Polka Dot Blouse"], "Athleisure": ["Tech-knit Joggers", "Cropped Hoodie"], "Bohemian": ["Floral Maxi Skirt", "Embroidered Vest"]},
                "Business Meeting": {"Minimalist": ["Silk Slip Skirt", "Oversized Blazer"], "Avant-garde": ["Power Suit with Cape", "Sculptural Shirt"], "Vintage": ["Tweed Jacket", "Pencil Skirt"], "Athleisure": ["Stretch Blazer", "Technical Trousers"], "Bohemian": ["Velvet Blazer", "Paisley Blouse"]},
                "Elegant Gala": {"Minimalist": ["Satin Column Gown", "Sheer Wrap"], "Avant-garde": ["Metallic Mesh Dress", "Structured Bolero"], "Vintage": ["Lace Mermaid Gown", "Fur Stole"], "Athleisure": ["Scuba-fabric Gown", "Minimalist Sneakers"], "Bohemian": ["Silk Chiffon Gown", "Beaded Cape"]},
                "Beach Day": {"Minimalist": ["Cotton Kaftan", "Wide-leg Pants"], "Avant-garde": ["Geometric Swimsuit", "Mesh Cover-up"], "Vintage": ["Retro One-piece", "Straw Hat"], "Athleisure": ["UV-protect Rashguard", "Board Shorts"], "Bohemian": ["Crochet Cover-up", "Sarong"]},
                "Gym/Workout": {"Minimalist": ["Seamless Set", "Zip Jacket"], "Avant-garde": ["Holographic Leggings", "Neon Bra"], "Vintage": ["Color-block Tracksuit", "Headband"], "Athleisure": ["Compression Tights", "Performance Tank"], "Bohemian": ["Tie-dye Leggings", "Loose Yoga Top"]}
            },
            "Masculine": {
                "Casual Coffee": {"Minimalist": ["Crewneck Sweater", "Slim Chinos"], "Avant-garde": ["Drop-crotch Pants", "Longline Tee"], "Vintage": ["Harrington Jacket", "Selvedge Denim"], "Athleisure": ["Tech Fleece Hoodie", "Knit Joggers"], "Bohemian": ["Patterned Cardigan", "Corduroy Pants"]},
                "Business Meeting": {"Minimalist": ["Unstructured Blazer", "Oxford Shirt"], "Avant-garde": ["Double-breasted Suit", "Bold Patterned Shirt"], "Vintage": ["Three-piece Tweed Suit", "Club Collar Shirt"], "Athleisure": ["Hybrid Suit Jacket", "Performance Shirt"], "Bohemian": ["Velvet Sportcoat", "Mandarin Collar Shirt"]},
                "Elegant Gala": {"Minimalist": ["Midnight Blue Tuxedo", "White Shirt"], "Avant-garde": ["Brocade Dinner Jacket", "Leather Pants"], "Vintage": ["Velvet Smoking Jacket", "Bow Tie"], "Athleisure": ["Technical Fabric Tuxedo", "Designer Trainers"], "Bohemian": ["Embroidered Suit", "Silk Scarf"]},
                "Beach Day": {"Minimalist": ["Linen Shirt", "Tailored Swim Shorts"], "Avant-garde": ["Graphic Print Kimono", "Mesh Shorts"], "Vintage": ["Retro Cabana Set", "Aviators"], "Athleisure": ["Performance Surf Tee", "Board Shorts"], "Bohemian": ["Batik Print Shirt", "Straw Fedora"]},
                "Gym/Workout": {"Minimalist": ["Tech-mesh Tee", "Running Shorts"], "Avant-garde": ["Reflective Windbreaker", "Compression Tights"], "Vintage": ["Retro Varsity Jacket", "Sweatpants"], "Athleisure": ["Muscle Tank", "Lifting Shorts"], "Bohemian": ["Loose Cotton Tee", "Harem Joggers"]}
            }
        },
        "Shoes": {
            "Feminine": {"Minimalist": "Leather Mules", "Avant-garde": "Platform Platforms", "Vintage": "Mary Janes", "Athleisure": "Knit Trainers", "Bohemian": "Gladiator Sandals"},
            "Masculine": {"Minimalist": "Clean White Sneakers", "Avant-garde": "Combat Boots", "Vintage": "Brogues", "Athleisure": "Running Shoes", "Bohemian": "Espadrilles"}
        },
        "Accessories": {
            "Minimalist": "Titanium Watch", "Avant-garde": "Geometric Eyewear", "Vintage": "Heritage Timepiece", "Athleisure": "Smart Fitness Band", "Bohemian": "Handcrafted Jewelry"
        }
    }

    # Fallback for Unisex (mix of both)
    current_gender = gender if gender in ["Masculine", "Feminine"] else "Masculine"
    
    # Select Clothing
    occasion_db = DB["Clothing"].get(current_gender, {}).get(occasion, {})
    clothing_items = occasion_db.get(style, ["Essential Silhouettes", "Coordinated Pieces"])
    
    # Weather adjustments
    if weather == "Cold":
        clothing_items = [f"Thermal {item}" if "Jacket" not in item and "Blazer" not in item else item for item in clothing_items]
        clothing_items.append("Insulated Overcoat")
    elif weather == "Rainy":
        clothing_items.append("Water-resistant Shell")
    elif weather == "Sunny":
        clothing_items = [item.replace("Wool", "Linen").replace("Heavy", "Lightweight") for item in clothing_items]

    # Build response categories
    resp_categories = {
        "Clothing": [{"name": item, "image": f"https://images.unsplash.com/photo-1594932224828-b4b059b6f68d?w=400&h=500&fit=crop" if current_gender == "Masculine" else "https://images.unsplash.com/photo-1539109132304-3518110dd629?w=400&h=500&fit=crop"} for item in clothing_items],
        "Shoes": [{"name": DB["Shoes"].get(current_gender, {}).get(style, "Premium Footwear"), "image": "https://images.unsplash.com/photo-1549298916-b41d501d3772?w=400&h=500&fit=crop" if current_gender == "Masculine" else "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=400&h=500&fit=crop"}],
        "Accessories": [{"name": DB["Accessories"].get(style, "Luxury Accessory"), "image": "https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=400&h=500&fit=crop"}],
        "Makeup/Grooming": [{"name": "Signature Scent" if current_gender == "Masculine" else "Artisanal Palette", "image": "https://images.unsplash.com/photo-1541643600914-78b084683601?w=400&h=500&fit=crop"}]
    }

    # Anchor piece logic
    if specific_piece:
        resp_categories["Clothing"].insert(0, {"name": specific_piece, "image": "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=400&h=500&fit=crop"})
        reasoning.append({"agent": "Lead Stylist", "thought": f"Centering the silhouette around the '{specific_piece}' for maximum aesthetic impact."})

    # Metrics
    metrics = {
        "Minimalist": {"Elegance": 90, "Comfort": 95, "Trendiness": 70, "Versatility": 100},
        "Avant-garde": {"Elegance": 75, "Comfort": 40, "Trendiness": 100, "Versatility": 30},
        "Vintage": {"Elegance": 85, "Comfort": 70, "Trendiness": 80, "Versatility": 60},
        "Athleisure": {"Elegance": 50, "Comfort": 100, "Trendiness": 85, "Versatility": 80},
        "Bohemian": {"Elegance": 70, "Comfort": 90, "Trendiness": 75, "Versatility": 50}
    }

    suggestion = f"Our agents have synthesized a bespoke {style.lower()} look for your {occasion.lower()} in {weather.lower()} conditions. The selection emphasizes the {gender.lower()} silhouette while maintaining situational performance."

    return jsonify({
        "suggestion": suggestion,
        "categories": resp_categories,
        "reasoning": reasoning,
        "metrics": metrics.get(style, {"Elegance": 80, "Comfort": 80, "Trendiness": 80, "Versatility": 80}),
        "status": "success"
    })

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == '__main__':
    print("-" * 50)
    print("Wardrobe Wizard is starting and will open automatically...")
    print("Please visit: http://127.0.0.1:5000 if it doesn't open.")
    print("-" * 50)
    # Open browser after a short delay to ensure server has started
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True, port=5000, use_reloader=False) # Disable reloader to prevent multiple browser tabs from opening
