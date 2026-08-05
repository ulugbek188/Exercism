"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    for item in items_to_add:
        if item in current_cart:
            current_cart[item] += 1
        else:
            current_cart[item] = 1

    return current_cart
    """Add items to shopping cart.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """


def read_notes(notes):
    card = {}

    for item in notes:
        if item in card:
            card[item] += 1 
        else:
            card[item] = 1
    return card
    
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """

def update_recipes(ideas, recipe_updates):
    for recipe_name, new_recipe in recipe_updates:
        ideas[recipe_name] = new_recipe

    return ideas
    """Update the recipe ideas dictionary.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """


def sort_entries(cart):
    return dict(sorted(cart.items()))
    
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """


def send_to_store(cart, aisle_mapping):
    a = {}

    for item in sorted(cart, reverse=True):
        a[item] = [
            cart[item],
            aisle_mapping[item][0],
            aisle_mapping[item][1]
        ]
    return a
    

    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """


def update_store_inventory(fulfillment_cart, store_inventory):
    for item in fulfillment_cart:
        ordered_quantity = fulfillment_cart[item][0]

        store_inventory[item][0] -= ordered_quantity

        if store_inventory[item][0] == 0:
            store_inventory[item][0] = "Out of Stock"

    return store_inventory
        
    """Update store inventory levels with user order.

    Parameters:
        fulfillment cart (dict): The fulfillment cart to send to store.
        store_inventory (dict): The stores available inventory.

    Returns:
        dict: The store_inventory updated.
    """

