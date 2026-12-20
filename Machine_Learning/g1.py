import streamlit as st

# Sample dictionary data
sample_dict = {
    "Alice": 25,
    "Bob": 30,
    "Charlie": 35,
    "Diana": 40,
    "Eve": 45
}

# Streamlit app
st.title("Dictionary Operations Dashboard")
st.write("This dashboard demonstrates basic operations with dictionaries.")

# Display the original dictionary
st.subheader("Original Dictionary")
st.write(sample_dict)

# Dictionary operations
st.subheader("Dictionary Operations")

# Get keys
keys = list(sample_dict.keys())
st.write("Keys:", keys)

# Get values
values = list(sample_dict.values())
st.write("Values:", values)

# Add a new key-value pair
sample_dict["Frank"] = 50
st.write("Dictionary after adding a new key-value pair ('Frank': 50):", sample_dict)

# Remove a key-value pair
removed_value = sample_dict.pop("Alice", None)
st.write(f"Dictionary after removing 'Alice' (value was {removed_value}):", sample_dict)

# Check if a key exists
key_to_check = "Bob"
key_exists = key_to_check in sample_dict
st.write(f"Does the key '{key_to_check}' exist in the dictionary? {key_exists}")

# Display the length of the dictionary
dict_length = len(sample_dict)
st.write("Length of the dictionary:", dict_length)

# Run the Streamlit app
# To run this script, use the command: `streamlit run streamlit_dashboard.py`