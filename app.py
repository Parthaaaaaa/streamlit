# app.py
import streamlit as st
import pandas as pd

# Sample Book Inventory
books = [
    {"Title": "The God of Small Things", "Author": "Arundhati Roy", "Genre": "Fiction", "Price": 350},
    {"Title": "Wings of Fire", "Author": "A. P. J. Abdul Kalam", "Genre": "Autobiography", "Price": 400},
    {"Title": "1984", "Author": "George Orwell", "Genre": "Dystopian", "Price": 300},
    {"Title": "To Kill a Mockingbird", "Author": "Harper Lee", "Genre": "Classic", "Price": 280},
    {"Title": "The Alchemist", "Author": "Paulo Coelho", "Genre": "Fiction", "Price": 320},
]

df = pd.DataFrame(books)

# Streamlit Page Config
st.set_page_config(page_title="Bookstore App", layout="wide")
st.title("📚 Online Bookstore")

# Sidebar Search & Filter
st.sidebar.header("Search & Filter")
search = st.sidebar.text_input("Search by title or author")
genre_filter = st.sidebar.selectbox("Filter by genre", ["All"] + list(df["Genre"].unique()))

# Filtered Data
filtered_books = df.copy()
if search:
    filtered_books = filtered_books[filtered_books.apply(lambda row: search.lower() in row["Title"].lower() 
                                                         or search.lower() in row["Author"].lower(), axis=1)]
if genre_filter != "All":
    filtered_books = filtered_books[filtered_books["Genre"] == genre_filter]

st.subheader("Available Books")
st.dataframe(filtered_books, use_container_width=True)

# Cart Management
if "cart" not in st.session_state:
    st.session_state.cart = []

selected_book = st.selectbox("Select a book to add to cart", ["None"] + list(filtered_books["Title"]))
if selected_book != "None":
    if st.button("Add to Cart"):
        book_data = df[df["Title"] == selected_book].to_dict(orient="records")[0]
        st.session_state.cart.append(book_data)
        st.success(f"Added '{selected_book}' to cart!")\

# View Cart
st.subheader("🛒 Shopping Cart")
if st.session_state.cart:
    cart_df = pd.DataFrame(st.session_state.cart)
    st.table(cart_df)
    total_price = sum(item["Price"] for item in st.session_state.cart)
    st.write(f"**Total: ₹{total_price}**")
else:
    st.info("Your cart is empty.")
