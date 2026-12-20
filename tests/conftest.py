import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


@pytest.fixture
def first_product() -> Product:
    """Первый товар для тестов."""
    return Product(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, gray",
        price=180000.0,
        quantity=5,
    )


@pytest.fixture
def second_product() -> Product:
    """Второй товар для тестов."""
    return Product(
        name="Iphone 15",
        description="512GB, gray space",
        price=210000.0,
        quantity=8,
    )


@pytest.fixture
def third_product() -> Product:
    """Третий товар для тестов."""
    return Product(
        name="Xiaomi Redmi Note 11",
        description="1024GB, blue",
        price=31000.0,
        quantity=14,
    )


@pytest.fixture
def fourth_product() -> Product:
    """Четвёртый товар для тестов."""
    return Product(
        name="55 QLED 4K",
        description="4K TV",
        price=123000.0,
        quantity=7,
    )


@pytest.fixture
def fifth_product() -> Product:
    """Пятый товар для тестов."""
    return Product(
        name="65 QLED 4K",
        description="4K TV",
        price=150000.0,
        quantity=3,
    )


@pytest.fixture
def first_category(
    first_product: Product,
    second_product: Product,
    third_product: Product,
) -> Category:
    """Первая категория с тремя товарами."""
    return Category(
        name="Smartphones",
        description="Mobile phones",
        products=[first_product, second_product, third_product],
    )


@pytest.fixture
def second_category(
    fourth_product: Product,
    fifth_product: Product,
) -> Category:
    """Вторая категория с двумя товарами."""
    return Category(
        name="TVs",
        description="Televisions",
        products=[fourth_product, fifth_product],
    )


@pytest.fixture
def smartphone1() -> Smartphone:
    """Первый смартфон для тестов."""
    return Smartphone(
        name="Samsung Galaxy S23 Ultra",
        description="256GB, Серый цвет, 200MP камера",
        price=180000.0,
        quantity=5,
        efficiency=95.5,
        model="S23 Ultra",
        memory=256,
        color="Серый",
    )


@pytest.fixture
def smartphone2() -> Smartphone:
    """Второй смартфон для тестов."""
    return Smartphone(
        name="Iphone 15",
        description="512GB, Gray space",
        price=210000.0,
        quantity=8,
        efficiency=98.2,
        model="15",
        memory=512,
        color="Gray space",
    )


@pytest.fixture
def grass1() -> LawnGrass:
    """Первая газонная трава для тестов."""
    return LawnGrass(
        name="Газонная трава",
        description="Элитная трава для газона",
        price=500.0,
        quantity=20,
        country="Россия",
        germination_period="7 дней",
        color="Зеленый",
    )


@pytest.fixture
def grass2() -> LawnGrass:
    """Вторая газонная трава для тестов."""
    return LawnGrass(
        name="Газонная трава 2",
        description="Выносливая трава",
        price=450.0,
        quantity=15,
        country="США",
        germination_period="5 дней",
        color="Темно-зеленый",
    )
