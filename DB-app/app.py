from core import app
from flask import redirect, request, url_for
from flask.templating import render_template
from models import Product, Supplier, Customer, Warehouse, Orders, Order_Item, Product_Supplier, Shelf, Address

# HOME PAGE
@app.route('/')
def index():
    return render_template('index.html' )

# ==================== ADDRESS ROUTES ====================

# VIEW ALL ADDRESSES
@app.route('/get_Address', methods=['GET'])
@app.route('/addresses', methods=['GET'])
@app.route('/addresses/', methods=['GET'])
def get_Address():
    addresses = Address.get_Address()
    return render_template('Address.html', Address=addresses)

# RENDER FORM TO ADD ADDRESS
@app.route('/add_Address')
@app.route('/addresses/add')
def add_Address_form():
    return render_template('add_Address.html')

# ADD ADDRESS
@app.route('/add_Address', methods=["POST"])
@app.route('/addresses/add', methods=["POST"])
def add_Address():
    Street = request.form.get("Street")
    City = request.form.get("City")
    State = request.form.get("State")
    Zip_Code = request.form.get("Zip_Code")

    if Street != '' and City != '' and State != '':
        Address.add_Address(Street, City, State, Zip_Code)
        return redirect('/get_Address')
    else:
        return redirect('/add_Address')

# DELETE ADDRESS
@app.route('/delete_Address/<int:id>')
@app.route('/addresses/<int:id>/delete')
@app.route('/addresses/<int:id>/delete/', defaults={})
def delete_Address(id):
    try:
        Address.delete_Address(id)
        return redirect('/get_Address' )
    finally:
        return redirect('/get_Address' )

# ==================== PRODUCT ROUTES ====================

# VIEW ALL PRODUCTS
@app.route('/get_Product', methods=['GET'])
@app.route('/products', methods=['GET'])
def get_Product():
    Products = Product.get_Product()
    return render_template('Product.html', Product=Products)

# RENDER FORM TO ADD PRODUCT
@app.route('/add_Product')
@app.route('/products/add')
def add_product_form():
    return render_template('add_Product.html')

# ADD PRODUCT
@app.route('/add_Product', methods=["POST"])
@app.route('/products/add', methods=["POST"])
def add_Product():
    print("made it too app.py")
    SKU = request.form.get("SKU")
    Product_Name = request.form.get("Product_Name")
    Product_Stock = request.form.get("Product_Stock", 0)
    Sales_Price = request.form.get("Sales_Price")
    Cost_Price = request.form.get("Cost_Price")
    Min_Stock_Level = request.form.get("Min_Stock_Level", 0)
    Image_ID = request.form.get("Image_ID")
    if Image_ID == '' or Image_ID is None:
        Image_ID = None
    if SKU != '' and Product_Name != '' and Sales_Price != '':
        Product.add_Product(SKU, Product_Name, Product_Stock, Sales_Price, Cost_Price, Min_Stock_Level, Image_ID)
        return redirect('/get_Product')
    else:
        return redirect('/add_Product')

# VIEW SINGLE PRODUCT
@app.route('/get_Product/<int:id>', methods=['GET'])
@app.route('/products/<int:id>', methods=['GET'])
def get_single_Product(id):
    Product_id = Product.get_Product(id)
    return render_template('Product_detail.html', Product=Product_id)

# DELETE PRODUCT
@app.route('/delete_Product/<int:id>')
@app.route('/products/<int:id>/delete')
def delete_Product(id):
    try:
        Product.delete_Product(id)
        return redirect('/get_Product')
    finally:
        return redirect('/get_Product')


# ==================== SUPPLIER ROUTES ====================

# VIEW ALL SUPPLIERS
@app.route('/get_Supplier', methods=['GET'])
@app.route('/suppliers', methods=['GET'])
def get_suppliers():
    suppliers = Supplier.get_suppliers()
    return render_template('suppliers.html', suppliers=suppliers)

# RENDER FORM TO ADD SUPPLIER
@app.route('/add_supplier')
@app.route('/suppliers/add')
def add_supplier_form():
    Addresses = Address.get_Address()
    return render_template('add_supplier.html', Address=Addresses)

# ADD SUPPLIER
@app.route('/add_supplier', methods=["POST"])
@app.route('/suppliers/add', methods=["POST"])
def add_supplier():
    Supplier_Name = request.form.get("Supplier_Name")
    # Address handling in model not implemented; create inline address if provided
    Street = request.form.get("Street")
    City = request.form.get("City")
    State = request.form.get("State")
    Zip_Code = request.form.get("Zip_Code")

    if Supplier_Name != '':
        if Street and City and State:
            Address.add_Address(Street, City, State, Zip_Code)
        Supplier.add_supplier(Supplier_Name)
        return redirect('/get_Supplier')
    else:
        return redirect('/add_supplier')

# VIEW SINGLE SUPPLIER
@app.route('/get_supplier/<int:id>', methods=['GET'])
@app.route('/suppliers/<int:id>', methods=['GET'])
def get_supplier(id):
    # model exposes only get_suppliers(); fetch all and find matching id
    suppliers = Supplier.get_suppliers()
    supplier = None
    try:
        # suppliers is expected to be a list of dicts
        for s in suppliers:
            if int(s.get('Supplier_ID') or s.get('SupplierId') or 0) == int(id):
                supplier = s
                break
    except Exception:
        supplier = None
    return render_template('supplier_detail.html', supplier=supplier)

# DELETE SUPPLIER
@app.route('/delete_supplier/<int:id>')
@app.route('/suppliers/<int:id>/delete')
def delete_supplier(id):
    Supplier.delete_supplier(id)
    return redirect('/get_Supplier')

# ==================== CUSTOMER ROUTES ====================

# VIEW ALL CUSTOMERS
@app.route('/get_Customers', methods=['GET'])
@app.route('/customers', methods=['GET'])
def get_Customers():
    customers = Customer.get_Customers()
    return render_template('Customers.html', Customers=customers)

# RENDER FORM TO ADD CUSTOMER
@app.route('/add_Customer')
@app.route('/customers/add')
def add_Customer_form():
    return render_template('add_Customer.html')

# ADD CUSTOMER
@app.route('/add_Customer', methods=["POST"])
@app.route('/customers/add', methods=["POST"])
def add_Customer():
    Customer_Firstname = request.form.get("Customer_Firstname")
    Customer_Lastname = request.form.get("Customer_Lastname")
    Address_ID = request.form.get("Address_ID")
    if Customer_Firstname != '' and Customer_Lastname != '':
        Customer.add_Customer(Customer_Firstname, Customer_Lastname, Address_ID)
        return redirect('/get_Customers')
    else:
        return redirect('/add_Customer')

# VIEW SINGLE CUSTOMER
@app.route('/get_Customer/<int:id>', methods=['GET'])
@app.route('/customers/<int:id>', methods=['GET'])
def get_Customer(id):
    customers = Customer.get_Customers()
    customer = None
    try:
        for c in customers:
            if int(c.get('Customer_ID') or 0) == int(id):
                customer = c
                break
    except Exception:
        customer = None
    return render_template('customer_detail.html', customer=customer)

# DELETE CUSTOMER
@app.route('/delete_Customer/<int:id>')
@app.route('/customers/<int:id>/delete')
def delete_Customer(id):
    try:
        Customer.delete_Customer(id)
        return redirect('/get_Customers')
    finally:
        return redirect('/get_Customers')

# ==================== WAREHOUSE ROUTES ====================

# VIEW ALL WAREHOUSE
@app.route('/get_Warehouse', methods=['GET'])
@app.route('/warehouses', methods=['GET'])
def get_Warehouse():
    Warehouses = Warehouse.get_Warehouse()
    return render_template('Warehouse.html', Warehouse=Warehouses)

# RENDER FORM TO ADD WAREHOUSE
@app.route('/add_Warehouse')
@app.route('/warehouses/add')
def add_Warehouse_form():
    Warehouses = Warehouse.get_Warehouse()
    return render_template('add_Warehouse.html', Warehouses=Warehouses)

# ADD WAREHOUSE
@app.route('/add_Warehouse', methods=["POST"])
@app.route('/warehouses/add', methods=['POST'])
def add_Warehouse():
    Warehouse_Name = request.form.get("Warehouse_Name")
    Address_ID = request.form.get("Address_ID")
    if Warehouse_Name != '':
        Warehouse.add_Warehouse(Warehouse_Name, Address_ID)
        return redirect('/get_Warehouse')
    else:
        return redirect('/add_Warehouse')

# VIEW SINGLE WAREHOUSE WITH SHELVES
@app.route('/get_warehouse/<int:id>', methods=['GET'])
@app.route('/warehouses/<int:id>', methods=['GET'])
def get_warehouse(id):
    warehouses = Warehouse.get_Warehouses()
    warehouse = None
    try:
        for w in warehouses:
            if int(w.get('Warehouse_ID') or 0) == int(id):
                warehouse = w
                break
    except Exception:
        warehouse = None
    shelves = Shelf.get_shelves()
    return render_template('warehouse_detail.html', warehouse=warehouse, shelves=shelves)

# DELETE WAREHOUSE
@app.route('/delete_Warehouse/<int:id>')
@app.route('/warehouses/<int:id>/delete')
def delete_warehouse(id):
    try:
        Warehouse.delete_Warehouse(id)
        return redirect('/get_Warehouse')
    finally:
        return redirect('/get_Warehouse')

# ==================== SHELF ROUTES ====================

# VIEW ALL SHELVES
@app.route('/get_shelves', methods=['GET'])
@app.route('/shelves', methods=['GET'])
def get_shelves():
    shelves = Shelf.get_shelves()
    return render_template('shelves.html', shelves=shelves)

# RENDER FORM TO ADD SHELF
@app.route('/add_shelf')
@app.route('/shelves/add')
def add_shelf_form():
    warehouses = Warehouse.get_Warehouses()
    return render_template('add_shelf.html', warehouses=warehouses)

# ADD SHELF
@app.route('/add_shelf', methods=["POST"])
@app.route('/shelves/add', methods=['POST'])
def add_shelf():
    Warehouse_ID = request.form.get("Warehouse_ID")
    Bin_num = request.form.get("Bin_num")
    Shelf_num = request.form.get("Shelf_num")
    Aisle_num = request.form.get("Aisle_num")

    if Warehouse_ID != '' and Bin_num != '':
        Shelf.add_shelf(Bin_num, Shelf_num, Aisle_num)
        return redirect('/get_shelves')
    else:
        return redirect('/add_shelf')

# VIEW SINGLE SHELF
@app.route('/get_shelf/<int:id>', methods=['GET'])
@app.route('/shelves/<int:id>', methods=['GET'])
def get_shelf(id):
    shelves = Shelf.get_shelves()
    shelf = None
    try:
        for s in shelves:
            if int(s.get('Shelf_ID') or 0) == int(id):
                shelf = s
                break
    except Exception:
        shelf = None
    return render_template('shelf_detail.html', shelf=shelf)

# DELETE SHELF
@app.route('/delete_shelf/<int:id>')
@app.route('/shelves/<int:id>/delete')
def delete_shelf(id):
    Shelf.delete_shelf(id)
    return redirect('/get_shelves')

# VIEW SHELVES BY WAREHOUSE
@app.route('/get_warehouse_shelves/<int:warehouse_id>', methods=['GET'])
@app.route('/warehouses/<int:warehouse_id>/shelves', methods=['GET'])
def get_warehouse_shelves(warehouse_id):
    warehouses = Warehouse.get_Warehouses()
    warehouse = None
    try:
        for w in warehouses:
            if int(w.get('Warehouse_ID') or 0) == int(warehouse_id):
                warehouse = w
                break
    except Exception:
        warehouse = None
    shelves = Shelf.get_shelves()
    return render_template('warehouse_shelves.html', warehouse=warehouse, shelves=shelves)

# ==================== ORDER ROUTES ====================

# VIEW ALL ORDERS
@app.route('/get_orders', methods=['GET'])
@app.route('/orders', methods=['GET'])
def get_orders():
    orders = Orders.get_Orders()
    return render_template('orders.html', orders=orders)

# RENDER FORM TO ADD ORDER
@app.route('/add_order')
@app.route('/orders/add')
def add_order_form():
    customers = Customer.get_Customers()
    warehouses = Warehouse.get_Warehouses()
    products = Product.get_Product()
    return render_template('add_order.html', customers=customers, warehouses=warehouses, products=products)

# ADD ORDER
@app.route('/add_order', methods=["POST"] )
@app.route('/orders/add', methods=['POST'] )
def add_order():
    Customer_ID = request.form.get("Customer_ID" )
    Warehouse_ID = request.form.get("Warehouse_ID" )
    Tracking_Number = request.form.get("Tracking_Number" )
    Package_Status = request.form.get("Package_Status", "Pending" )
    Total_Price = request.form.get("Total_Price")

    if Customer_ID != '' and Warehouse_ID != '' and Total_Price != '':
        Orders.add_Order(Tracking_Number, Package_Status, Total_Price)
        return redirect('/get_orders')
    else:
        return redirect('/add_order')

# VIEW ORDER DETAILS WITH ITEMS
@app.route('/get_order/<int:id>', methods=['GET'])
@app.route('/orders/<int:id>', methods=['GET'])
def get_order(id):
    orders = Orders.get_Orders()
    order = None
    try:
        for o in orders:
            if int(o.get('Order_ID') or 0) == int(id):
                order = o
                break
    except Exception:
        order = None
    order_items = Order_Item.get_Order_Items ()
    # filter order_items for this order
    filtered_items = []
    try:
        for oi in order_items:
            if int(oi.get('Order_ID') or 0) == int(id):
                filtered_items.append(oi )
    except Exception:
        filtered_items = []
    return render_template('order_detail.html', order=order, order_items=filtered_items)

# DELETE ORDER
@app.route('/delete_order/<int:id>')
@app.route('/orders/<int:id>/delete')
def delete_order(id):
    Orders.delete_Order(id)
    return redirect('/get_orders')

# ==================== ORDER ITEM ROUTES ====================

# VIEW ALL ORDER ITEMS
@app.route('/get_order_items', methods=['GET'])
@app.route('/get_Order_Items', methods=['GET'])
@app.route('/order_items', methods=['GET'])
@app.route('/order_Items', methods=['GET'])
def get_order_items():
    order_items = Order_Item.get_Order_Items()
    return render_template('order_items.html', order_items=order_items)

# ADD ORDER ITEM TO EXISTING ORDER
@app.route('/add_order_item/<int:order_id>')
@app.route('/orders/<int:order_id>/items/add')
def add_order_item_form(order_id):
    orders = Orders.get_Orders()
    order = None
    try:
        for o in orders:
            if int(o.get('Order_ID') or 0) == int(order_id):
                order = o
                break
    except Exception:
        order = None
    products = Product.get_Product()
    return render_template('add_order_item.html', order=order, products=products)

# ADD ORDER ITEM
@app.route('/add_order_item', methods=["POST"])
@app.route('/order_items/add', methods=['POST'])
def add_order_item():
    Order_ID = request.form.get("Order_ID")
    Product_ID = request.form.get("Product_ID")
    Quantity = request.form.get("Quantity")
    Unit_Price = request.form.get("Unit_Price")
    Subtotal = request.form.get("Subtotal")

    if Order_ID != '' and Product_ID != '' and Quantity != '':
        Order_Item.add_Order_Item(Order_ID, Product_ID, Quantity, Subtotal)
        return redirect(url_for('get_order', id=Order_ID))
    else:
        return redirect(url_for('add_order_item_form', order_id=Order_ID))

# DELETE ORDER ITEM
@app.route('/delete_order_item/<int:id>')
@app.route('/order_items/<int:id>/delete')
def delete_order_item(id):
    # fetch order item (model doesn't expose single-get, so retrieve all and find)
    items = Order_Item.get_Order_Items()
    order_id = None
    try:
        for it in items:
            if int(it.get('Order_Item_ID') or 0) == int(id):
                order_id = it.get('Order_ID')
                break
    except Exception:
        order_id = None
    Order_Item.delete_Order_Item(id)
    if order_id:
        return redirect(url_for('get_order', id=order_id))
    return redirect('/get_order_items')

# ==================== PRODUCT-SUPPLIER RELATIONSHIP ====================

# VIEW SUPPLIERS FOR A PRODUCT
@app.route('/get_product_suppliers/<int:id>', methods=['GET'])
@app.route('/products/<int:id>/suppliers', methods=['GET'])
def get_product_suppliers(id):
    products = Product.get_Product(id)
    product = products
    suppliers = Product_Supplier.get_product_supplier()
    return render_template('product_suppliers.html', product=product, suppliers=suppliers)

# LIST ALL PRODUCT-SUPPLIER RELATIONSHIPS
@app.route('/product_suppliers', methods=['GET'] )
@app.route('/product_Suppliers', methods=['GET'] )
@app.route('/product-suppliers', methods=['GET'] )
@app.route('/get_product_suppliers', methods=['GET'] )
def list_product_suppliers():
    entries = Product_Supplier.get_product_supplier()
    return render_template('Product_Supplier.html', Product_Supplier=entries )

# GET SUPPLIERS NOT LINKED TO A PRODUCT
@app.route('/get_suppliers_not_for_product/<int:id>', methods=['GET'] )
@app.route('/products/<int:id>/suppliers/available', methods=['GET'] )
def get_suppliers_not_for_product(id):
    # Not implemented in model; fall back to listing all suppliers and product
    suppliers = Supplier.get_suppliers()
    product = Product.get_Product(id)
    return render_template('supplier_select.html', product=product, suppliers=suppliers)

# ADD SUPPLIER TO PRODUCT
@app.route('/add_supplier_to_product', methods=['POST'])
@app.route('/products/suppliers/add', methods=['POST'])
def add_supplier_to_product():
    Supplier_ID = request.form.get("Supplier_ID")
    Product_ID = request.form.get("Product_ID")
    Supplier_Price = request.form.get("Supplier_Price")

    if Supplier_ID and Product_ID and Supplier_Price:
        Product_Supplier.add_product_supplier(Supplier_ID, Supplier_Price)

    return redirect(url_for('get_product_suppliers', id=Product_ID))

# REMOVE SUPPLIER FROM PRODUCT
@app.route('/remove_supplier_from_product/<int:product_id>/<int:supplier_id>')
@app.route('/products/<int:product_id>/suppliers/<int:supplier_id>/remove')
def remove_supplier_from_product(product_id, supplier_id):
    # model exposes delete by id only; try to remove using available function
    Product_Supplier.delete_product_supplier({'Product_ID': product_id, 'Supplier_ID': supplier_id} if False else supplier_id)
    return redirect(url_for('get_product_suppliers', id=product_id))

if __name__=='__main__': 
    app.run(port=8001, debug=True )