from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE

BUN_NAME = 'black bun'
BUN_PRICE = 100

# Набор ингредиентов, из которых собирается бургер в фикстуре burger_with_ingredients:
# (тип, название, цена)
INGREDIENTS = [
    (INGREDIENT_TYPE_SAUCE, 'hot sauce', 100),
    (INGREDIENT_TYPE_FILLING, 'cutlet', 200),
    (INGREDIENT_TYPE_FILLING, 'dinosaur', 300),
]

# set_buns: цена булки -> ожидаемая цена бургера без ингредиентов (булка считается дважды)
SET_BUNS_PARAMS = [
    (100, 200),
    (250, 500),
    (10.5, 21),
]

# add_ingredient: цена ингредиента -> ожидаемая цена бургера с булкой за 100
ADD_INGREDIENT_PARAMS = [
    (0, 200),
    (100, 300),
    (0.5, 200.5),
]

FULL_RECEIPT = (
    '(==== black bun ====)\n'
    '= sauce hot sauce =\n'
    '= filling cutlet =\n'
    '= filling dinosaur =\n'
    '(==== black bun ====)\n'
    '\n'
    'Price: 800'
)

# remove_ingredient: индекс удаляемого ингредиента -> ожидаемый чек
REMOVE_INGREDIENT_PARAMS = [
    (0, '(==== black bun ====)\n= filling cutlet =\n= filling dinosaur =\n(==== black bun ====)\n\nPrice: 700'),
    (1, '(==== black bun ====)\n= sauce hot sauce =\n= filling dinosaur =\n(==== black bun ====)\n\nPrice: 600'),
    (2, '(==== black bun ====)\n= sauce hot sauce =\n= filling cutlet =\n(==== black bun ====)\n\nPrice: 500'),
]

# move_ingredient: (откуда, куда) -> ожидаемый чек
MOVE_INGREDIENT_PARAMS = [
    (0, 2, '(==== black bun ====)\n= filling cutlet =\n= filling dinosaur =\n= sauce hot sauce =\n'
           '(==== black bun ====)\n\nPrice: 800'),
    (2, 0, '(==== black bun ====)\n= filling dinosaur =\n= sauce hot sauce =\n= filling cutlet =\n'
           '(==== black bun ====)\n\nPrice: 800'),
    (2, 1, '(==== black bun ====)\n= sauce hot sauce =\n= filling dinosaur =\n= filling cutlet =\n'
           '(==== black bun ====)\n\nPrice: 800'),
]

# get_price: (цена булки, цены ингредиентов) -> ожидаемая цена бургера
GET_PRICE_PARAMS = [
    (100, [], 200),
    (200, [100], 500),
    (300, [100, 200, 300], 1200),
    (10.5, [0.25], 21.25),
]

# get_receipt: (тип, название, ожидаемая строка в чеке)
GET_RECEIPT_PARAMS = [
    (INGREDIENT_TYPE_SAUCE, 'hot sauce', '= sauce hot sauce ='),
    (INGREDIENT_TYPE_FILLING, 'cutlet', '= filling cutlet ='),
]

RECEIPT_TEMPLATE = (
    '(==== black bun ====)\n'
    '{line}\n'
    '(==== black bun ====)\n'
    '\n'
    'Price: 300'
)
