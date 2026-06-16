from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Company details configuration
COMPANY_NAME = "Passion Fort Ltd"
MOTTO = "Your trusted premium car dealership & chassis solutions partner"
WHATSAPP_NUMBER = "+2348068989204"
ALTERNATIVE_PHONE = "+2349083238735"
EMAIL = "Passionfortltd@gmail.com"
LOCATION = "31 Ogunsola Street, Oke Ira, Ogba, Lagos, Nigeria"

def generate_whatsapp_link(item_name):
    """Generates a custom API link to open WhatsApp with a pre-written message."""
    base_url = "https://wa.me/2348068989204"
    text = f"Hello Passion Fort, I am interested in inquiring about the {item_name}. Please send me more details, chassis condition, and pricing."
    encoded_text = text.replace(" ", "%20")
    return f"{base_url}?text={encoded_text}"

@app.route('/')
def home():
    featured_cars = [
        {
            "id": 1,
            "make": "Toyota",
            "model": "Camry XSE",
            "year": "2021",
            "price": "Contact for Price",
            "condition": "Foreign Used",
            "features": ["Panoramic Roof", "Leather Interior", "V6 Engine", "Alloy Wheels"],
            "image": "https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2021 Toyota Camry XSE")
        },
        {
            "id": 2,
            "make": "Lexus",
            "model": "RX 350 Luxury",
            "year": "2020",
            "price": "Contact for Price",
            "condition": "Foreign Used (Clean)",
            "features": ["Deep Navy Metallic", "Leather Seats", "Panoramic View", "Reverse Camera"],
            "image": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2020 Lexus RX 350")
        }
    ]
    return render_template('index.html', 
                           company_name=COMPANY_NAME, 
                           motto=MOTTO, 
                           cars=featured_cars, 
                           email=EMAIL, 
                           location=LOCATION,
                           phone=ALTERNATIVE_PHONE,
                           default_wa=f"https://wa.me/2348068989204?text=Hello%20Passion%20Fort,%20I'd%20like%20to%20make%20an%20inquiry.")

@app.route('/showroom')
def showroom():
    cars = [
        {
            "id": 1,
            "make": "Toyota",
            "model": "Camry XSE",
            "year": "2021",
            "price": "Contact for Price",
            "condition": "Foreign Used",
            "features": ["Panoramic Roof", "Leather Interior", "V6 Engine", "Alloy Wheels"],
            "image": "https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2021 Toyota Camry XSE")
        },
        {
            "id": 2,
            "make": "Lexus",
            "model": "RX 350 Luxury",
            "year": "2020",
            "price": "Contact for Price",
            "condition": "Foreign Used (Clean)",
            "features": ["Deep Navy Metallic", "Leather Seats", "Panoramic View", "Reverse Camera"],
            "image": "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2020 Lexus RX 350")
        },
        {
            "id": 3,
            "make": "Ford",
            "model": "Explorer Limited",
            "year": "2019",
            "price": "Contact for Price",
            "condition": "Foreign Used",
            "features": ["3-Row Seating", "EcoBoost V6", "4WD", "Touchscreen Infotainment"],
            "image": "https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2019 Ford Explorer Limited")
        },
        {
            "id": 4,
            "make": "Toyota",
            "model": "Sienna XLE",
            "year": "2018",
            "price": "Contact for Price",
            "condition": "Super Clean",
            "features": ["Dual Power Sliding Doors", "Leather Trim", "Family Edition", "Low Mileage"],
            "image": "https://images.unsplash.com/photo-1619550481274-04aa60f6db3c?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2018 Toyota Sienna XLE")
        },
        {
            "id": 5,
            "make": "Toyota",
            "model": "Prado TXL",
            "year": "2022",
            "price": "Contact for Price",
            "condition": "Foreign Used (Tokunbo)",
            "features": ["4x4 Drive", "Push Start", "7 Seats", "Turbo Diesel Engine"],
            "image": "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2022 Toyota Prado TXL")
        },
        {
            "id": 6,
            "make": "Mercedes-Benz",
            "model": "GLE 450 AMG Line",
            "year": "2021",
            "price": "Contact for Price",
            "condition": "Super Clean Tokunbo",
            "features": ["Ambient Lighting", "Burmester Sound", "Premium Chassis", "Panoramic Roof"],
            "image": "https://images.unsplash.com/photo-1617788138017-80ad40651399?auto=format&fit=crop&q=80&w=600",
            "wa_link": generate_whatsapp_link("2021 Mercedes GLE 450")
        }
    ]
    return render_template('showroom.html', company_name=COMPANY_NAME, motto=MOTTO, cars=cars, email=EMAIL, location=LOCATION, phone=ALTERNATIVE_PHONE, default_wa=f"https://wa.me/2348068989204?text=Hello%20Passion%20Fort,%20I'd%20like%20to%20make%20an%20inquiry.")

@app.route('/chassis')
def chassis():
    chassis_products = [
        {
            "id": 1,
            "name": "Toyota Hilux Heavy-Duty Chassis",
            "type": "Reinforced High-Tensile Steel",
            "compatibility": "2015 - 2026 Models",
            "condition": "Brand New / Certified",
            "description": "Engineered for heavy freight, payload stability, and rugged off-road structural integrity across Nigerian roads.",
            "wa_link": generate_whatsapp_link("Toyota Hilux Heavy-Duty Chassis")
        },
        {
            "id": 2,
            "name": "Toyota Hiace Commuter Structural Frame",
            "type": "Rigid Unibody Extension Frame",
            "compatibility": "Standard & Wide Body Models",
            "condition": "Certified Clean",
            "description": "Maximum build specifications optimized for commercial multi-passenger transport safety compliance.",
            "wa_link": generate_whatsapp_link("Toyota Hiace Commuter Frame Chassis")
        },
        {
            "id": 3,
            "name": "Lexus & Toyota Universal SUV Ladder Frame",
            "type": "Galvanized Anti-Corrosion Crossmembers",
            "compatibility": "Prado, Land Cruiser, GX series",
            "condition": "Direct Import (Zero Rust)",
            "description": "Premium shock-absorption ladder framing structured to rebuild and revive premium utility architectures.",
            "wa_link": generate_whatsapp_link("Universal SUV Ladder Frame")
        }
    ]
    return render_template('chassis.html', company_name=COMPANY_NAME, motto=MOTTO, products=chassis_products, email=EMAIL, location=LOCATION, phone=ALTERNATIVE_PHONE, default_wa=f"https://wa.me/2348068989204?text=Hello%20Passion%20Fort,%20I'd%20like%20to%20make%20an%20inquiry.")

@app.route('/contact')
def contact():
    return render_template('contact.html', company_name=COMPANY_NAME, motto=MOTTO, email=EMAIL, location=LOCATION, phone=ALTERNATIVE_PHONE, default_wa=f"https://wa.me/2348068989204?text=Hello%20Passion%20Fort,%20I'd%20like%20to%20make%20an%20inquiry.")

@app.route('/api/inventory')
def get_inventory():
    return jsonify({
        "company": COMPANY_NAME,
        "status": "active",
        "live_cars_count": 6,
        "chassis_products_count": 3
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
