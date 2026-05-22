# Import python packages
import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.functions import col

# Write directly to the app
st.title(":cup_with_straw: Customize Your Smoothie! :cup_with_straw:")
st.write(
  """Choose the fruits you want in your custom Smoothie!
  """
)

# Name input field
name_on_order = st.text_input('Name on Smoothie:')
st.write('The name on your Smoothie will be:', name_on_order)

session = get_active_session()
my_dataframe = session.table("smoothies.public.fruit_options").select(col('FRUIT_NAME'))

ingredients_list = st.multiselect(
    'Choose up to 5 ingredients:',
    my_dataframe
)

if ingredients_list:
    # Initialize empty string (NO space between quotes)
    ingredients_string = ''

    # Build the string by looping through selected fruits
    for fruit_chosen in ingredients_list:
        ingredients_string += fruit_chosen + ' '

    # Fixed INSERT statement - single quotes properly escaped
    my_insert_stmt = "insert into smoothies.public.orders(name_on_order, ingredients) values ('" + name_on_order + "','" + ingredients_string.strip() + "')"

    # Only insert when the user clicks the button
    time_to_insert = st.button('Submit Order')

    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        # Fun extra: name included in success message!
        st.success(f'Your Smoothie is ordered, {name_on_order}!', icon="✅")
