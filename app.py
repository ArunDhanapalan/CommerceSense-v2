# pyrefly: ignore [missing-import]
import streamlit as st
from main import Item, Inventory, Cart

if "inventory" not in st.session_state:
    st.session_state.inventory = Inventory()

if "cart" not in st.session_state:
    st.session_state.cart = Cart()

if "manager_logged_in" not in st.session_state:
    st.session_state.manager_logged_in = False

st.title("🛒 CommerceSense Storefront")

tab1, tab2 = st.tabs(["Manager Dashboard", "Customer Mode"])

with tab1:
    if not st.session_state.manager_logged_in:
        st.subheader("Manager Console Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username == "admin" and password == "admin":
                st.session_state.manager_logged_in = True
                st.success("Logged in successfully!")
                st.rerun()
            else:
                st.error("Invalid credentials. Try again.")
    else:
        col_hdr, col_btn = st.columns([5, 1])
        with col_hdr:
            st.subheader("Manager Dashboard Panel")
        with col_btn:
            if st.button("Logout"):
                st.session_state.manager_logged_in = False
                st.rerun()

        st.markdown("### Inventory Stock List")
        search_query_mgr = st.text_input("Search inventory", key="search_query_mgr")
        
        all_items = list(st.session_state.inventory)
        if search_query_mgr:
            filtered_items = [item for item in all_items if search_query_mgr.lower() in item.name.lower()]
        else:
            filtered_items = all_items

        stock_data = [
            {"Product Name": item.name, "Quantity": item.quantity, "Price (Rs.)": f"{item.price:.2f}"}
            for item in filtered_items
        ]
        if stock_data:
            st.table(stock_data)
        elif search_query_mgr:
            st.info("No matching items found in stock.")
        else:
            st.info("Out of stock.")

        st.markdown("---")
        st.subheader("Add Product")
        new_name = st.text_input("Name")
        new_qty = st.number_input("Stock Quantity", min_value=1, step=1)
        new_price = st.number_input("Unit Price (Rs.)", min_value=0.01)
        
        if st.button("Add to Stock"):
            if new_name:
                try:
                    st.session_state.inventory.add_item(Item(new_name, new_qty, new_price))
                    st.session_state.add_success = f"Product '{new_name}' added successfully!"
                    st.rerun()
                except Exception:
                    st.error("Duplicate product record! Use a different name.")
            else:
                st.warning("Please enter a valid product name.")

        st.markdown("---")
        st.subheader("Edit Product")
        if "edit_success" in st.session_state:
            st.success(st.session_state.edit_success)
            del st.session_state.edit_success

        edit_items_list = [item.name for item in st.session_state.inventory]
        if not edit_items_list:
            st.write("No products in inventory to edit.")
        else:
            edit_select = st.selectbox("Select product to edit", options=[""] + edit_items_list, key="edit_select")
            if edit_select:
                selected_item = st.session_state.inventory.get_item(edit_select)
                edit_name = st.text_input("New Name", value=selected_item.name, key=f"edit_name_{edit_select}")
                edit_qty = st.number_input("New Stock Quantity", min_value=0, step=1, value=selected_item.quantity, key=f"edit_qty_{edit_select}")
                edit_price = st.number_input("New Unit Price (Rs.)", min_value=0.01, value=selected_item.price, key=f"edit_price_{edit_select}")
                
                if st.button("Save Changes"):
                    if edit_name:
                        try:
                            if edit_name.lower() != selected_item.name.lower():
                                st.session_state.inventory.rename_item(selected_item.name, edit_name)
                            selected_item.quantity = edit_qty
                            selected_item.price = edit_price
                            st.session_state.edit_success = f"Product '{edit_name}' updated successfully!"
                            st.rerun()
                        except Exception:
                            st.error("A product with this name already exists in stock.")
                    else:
                        st.warning("Please enter a valid product name.")

        st.markdown("---")
        st.subheader("Remove Product")
        if "del_success" in st.session_state:
            st.success(st.session_state.del_success)
            del st.session_state.del_success

        items_list = [item.name for item in st.session_state.inventory]
        if not items_list:
            st.write("No products in inventory to remove.")
        else:
            del_name = st.selectbox("Select product to remove", options=[""] + items_list)
            if st.button("Delete Product"):
                if del_name:
                    st.session_state.inventory.remove_item(del_name)
                    st.session_state.del_success = f"Product '{del_name}' removed from stock!"
                    st.rerun()
                else:
                    st.warning("Please select a product to remove.")

with tab2:
    st.subheader("Browse & Purchase Products")
    if "cart_success" in st.session_state:
        st.success(st.session_state.cart_success)
        del st.session_state.cart_success
    if "checkout_success" in st.session_state:
        st.balloons()
        st.success("Payment successful! Thank you for shopping with us.")
        del st.session_state.checkout_success

    search_query_cust = st.text_input("Search catalog", key="search_query_cust")
    
    all_cust_items = list(st.session_state.inventory)
    if search_query_cust:
        filtered_cust_items = [item for item in all_cust_items if search_query_cust.lower() in item.name.lower()]
    else:
        filtered_cust_items = all_cust_items

    if not filtered_cust_items:
        if search_query_cust:
            st.warning("Sorry, it seems this item is not in stock.")
        else:
            st.info("No items currently in stock.")
    else:
        for item in filtered_cust_items:
            col1, col2, col3 = st.columns([3, 2, 2])
            with col1:
                st.markdown(f"**{item.name}**")
            with col2:
                st.write(f"Price: Rs. {item.price:.2f} (Stock: {item.quantity})")
            with col3:
                qty = st.number_input(
                    f"Quantity for {item.name}",
                    min_value=0,
                    max_value=item.quantity,
                    key=f"qty_{item.name}"
                )
                if qty > 0:
                    if st.button(f"Add {item.name} to Cart", key=f"btn_{item.name}"):
                        st.session_state.cart.add(item, qty)
                        item.quantity -= qty
                        st.session_state.cart_success = f"Added {qty} {item.name}(s) to cart!"
                        st.rerun()

    st.markdown("---")
    st.subheader("Shopping Cart")
    cart_count = st.session_state.cart.total_count
    if cart_count == 0:
        st.write("Your cart is empty.")
    else:
        count, pay, gst, total = st.session_state.cart.checkout()
        st.write(f"Total Items: {count}")
        st.write(f"Subtotal: Rs. {pay:.2f}")
        st.write(f"GST (18%): Rs. {gst:.2f}")
        st.write(f"**Grand Total: Rs. {total:.2f}**")
        if st.button("Checkout & Pay"):
            st.session_state.cart.clear()
            st.session_state.checkout_success = True
            st.rerun()
