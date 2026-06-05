from flask import Blueprint, render_template, request, redirect, url_for, session
from app.models import get_products, get_product_by_id

main = Blueprint('main', __name__)

USERNAME = "admin"
PASSWORD = "1234"
    


# Login Page
@main.route('/')
def login():
    return render_template('login.html')

@main.route('/login', methods=['POST'])
def login_validation():
    username = request.form['username']
    password = request.form['password']

    if username == USERNAME and password == PASSWORD:
        session['user'] = username
        session['cart'] = []  # Inisialisasi cart
        return redirect(url_for('main.menu'))
    else:
        return render_template('login.html', error="Invalid username or password")
    
# Menu Page
@main.route('/menu')
def menu():
    if 'user' not in session:
        return redirect(url_for('main.login'))

    products = get_products()

    image_map = {
        1: "baju_merah.png",
        2: "baju_biru.png",
        3: "kemeja_flanel.jpg",
        4: "jeans.jpg",
        5: "celana_kain.jpg",
        6: "sneakers.jpg",
        7: "sendal.jpg",
        8: "tas.jpg"
    }

    for product in products:
        product["image"] = image_map.get(product["id"])
        
    return render_template('menu.html', products=products)

# ADD TO CART
@main.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):

    if 'user' not in session:
        return redirect(url_for('main.login'))

    product = get_product_by_id(product_id)

    if product:

        image_map = {
            1: "kaos_merah.jpg",
            2: "kaos_biru.jpg",
            3: "kemeja_flanel.jpg",
            4: "celana_jeans.jpg",
            5: "celana_kain_coklat.jpg",
            6: "sepatu_sneakers.jpg",
            7: "sendal.jpg",
            8: "tas.jpg"
        }

        product["image"] = image_map.get(product["id"])

        cart = session.get('cart', [])

        cart.append(product)

        session['cart'] = cart

    return redirect(url_for('main.menu'))

# View Cart
@main.route('/cart')
def cart():
    if 'user' not in session:
        return redirect(url_for('main.login'))
      
    cart_items=session.get('cart', [])
    total = sum(item['harga'] for item in cart_items)

    return render_template('cart.html', cart_items=cart_items, total=total)

# Remove Carts
@main.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):

    if 'user' not in session:
        return redirect(url_for('main.login'))

    cart = session.get('cart', [])

    for item in cart:
        if item['id'] == product_id:
            cart.remove(item)
            break

    session['cart'] = cart

    return redirect(url_for('main.cart'))

# Logout
@main.route('/logout')
def logout():

    session.clear()

    return redirect(url_for('main.login'))