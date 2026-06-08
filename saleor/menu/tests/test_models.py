from unittest.mock import Mock

from ..models import Menu, MenuItem, MenuItemTranslation


def test_menu_str_returns_name():
    # given
    menu = Mock(spec=Menu)
    menu.name = "Main Menu"
    menu.__str__ = Menu.__str__

    # when / then
    assert str(menu) == "Main Menu"


def test_menu_item_str_returns_name():
    # given
    item = Mock(spec=MenuItem)
    item.name = "Home"
    item.__str__ = MenuItem.__str__

    # when / then
    assert str(item) == "Home"


def test_menu_item_linked_object_returns_category():
    # given
    item = Mock(spec=MenuItem)
    category_mock = Mock()
    item.category = category_mock
    item.collection = None
    item.page = None
    item.linked_object = MenuItem.linked_object.fget(item)

    # when / then
    assert item.linked_object is category_mock


def test_menu_item_linked_object_returns_collection():
    # given
    item = Mock(spec=MenuItem)
    item.category = None
    item.collection = Mock()
    item.page = None

    # when
    result = MenuItem.linked_object.fget(item)

    # then
    assert result is item.collection


def test_menu_item_linked_object_returns_page():
    # given
    item = Mock(spec=MenuItem)
    item.category = None
    item.collection = None
    item.page = Mock()

    # when
    result = MenuItem.linked_object.fget(item)

    # then
    assert result is item.page


def test_menu_item_linked_object_returns_none_when_all_empty():
    # given
    item = Mock(spec=MenuItem)
    item.category = None
    item.collection = None
    item.page = None

    # when
    result = MenuItem.linked_object.fget(item)

    # then
    assert result is None


def test_menu_item_translation_str():
    # given
    translation = Mock(spec=MenuItemTranslation)
    translation.name = "Startseite"
    translation.__str__ = MenuItemTranslation.__str__

    # when / then
    assert str(translation) == "Startseite"


def test_menu_item_translation_repr():
    # given
    translation = Mock(spec=MenuItemTranslation)
    translation.id = 42
    translation.name = "Startseite"
    translation.menu_item_id = 7

    # when
    result = MenuItemTranslation.__repr__(translation)

    # then
    assert "pk=42" in result
    assert "Startseite" in result
    assert "menu_item_pk=7" in result


def test_menu_item_translation_get_translated_object_id():
    # given
    translation = Mock(spec=MenuItemTranslation)
    translation.menu_item_id = 99

    # when
    result = MenuItemTranslation.get_translated_object_id(translation)

    # then
    assert result == ("MenuItem", 99)


def test_menu_item_translation_get_translated_keys():
    # given
    translation = Mock(spec=MenuItemTranslation)
    translation.name = "Translated Name"

    # when
    result = MenuItemTranslation.get_translated_keys(translation)

    # then
    assert result == {"name": "Translated Name"}
