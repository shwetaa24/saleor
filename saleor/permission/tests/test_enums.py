from ..enums import (
    PERMISSIONS_ENUMS,
    AccountPermissions,
    AppPermission,
    ChannelPermissions,
    CheckoutPermissions,
    DiscountPermissions,
    GiftcardPermissions,
    MenuPermissions,
    OrderPermissions,
    PagePermissions,
    PageTypePermissions,
    PaymentPermissions,
    PluginsPermissions,
    ProductPermissions,
    ProductTypePermissions,
    ShippingPermissions,
    SitePermissions,
    get_permissions_codename,
    get_permissions_enum_dict,
    get_permissions_enum_list,
    split_permission_codename,
)
from ..utils import (
    has_one_of_permissions,
    message_one_of_permissions_required,
    permission_required,
)


def test_base_permission_enum_codename():
    # given
    perm = AccountPermissions.MANAGE_USERS

    # when
    codename = perm.codename

    # then
    assert codename == "manage_users"


def test_base_permission_enum_codename_with_dotted_value():
    # given
    perm = CheckoutPermissions.HANDLE_TAXES

    # when
    codename = perm.codename

    # then
    assert codename == "handle_taxes"


def test_get_permissions_codename_returns_all_codenames():
    # when
    codenames = get_permissions_codename()

    # then
    assert "manage_users" in codenames
    assert "manage_staff" in codenames
    assert "manage_apps" in codenames
    assert "manage_channels" in codenames
    assert len(codenames) > 0


def test_get_permissions_enum_list_returns_tuples():
    # when
    perm_list = get_permissions_enum_list()

    # then
    assert len(perm_list) > 0
    names = [name for name, _ in perm_list]
    values = [value for _, value in perm_list]
    assert "MANAGE_USERS" in names
    assert "account.manage_users" in values


def test_get_permissions_enum_dict_returns_dict():
    # when
    perm_dict = get_permissions_enum_dict()

    # then
    assert perm_dict["MANAGE_USERS"] == AccountPermissions.MANAGE_USERS
    assert perm_dict["MANAGE_APPS"] == AppPermission.MANAGE_APPS
    assert perm_dict["MANAGE_CHANNELS"] == ChannelPermissions.MANAGE_CHANNELS


def test_split_permission_codename():
    # given
    permissions = ["account.manage_users", "order.manage_orders"]

    # when
    result = split_permission_codename(permissions)

    # then
    assert result == ["manage_users", "manage_orders"]


def test_permissions_enums_contains_all_enums():
    # then
    assert AccountPermissions in PERMISSIONS_ENUMS
    assert AppPermission in PERMISSIONS_ENUMS
    assert CheckoutPermissions in PERMISSIONS_ENUMS
    assert ChannelPermissions in PERMISSIONS_ENUMS
    assert DiscountPermissions in PERMISSIONS_ENUMS
    assert GiftcardPermissions in PERMISSIONS_ENUMS
    assert MenuPermissions in PERMISSIONS_ENUMS
    assert OrderPermissions in PERMISSIONS_ENUMS
    assert PagePermissions in PERMISSIONS_ENUMS
    assert PageTypePermissions in PERMISSIONS_ENUMS
    assert PaymentPermissions in PERMISSIONS_ENUMS
    assert PluginsPermissions in PERMISSIONS_ENUMS
    assert ProductPermissions in PERMISSIONS_ENUMS
    assert ProductTypePermissions in PERMISSIONS_ENUMS
    assert ShippingPermissions in PERMISSIONS_ENUMS
    assert SitePermissions in PERMISSIONS_ENUMS
    assert len(PERMISSIONS_ENUMS) == 16


def test_message_one_of_permissions_required():
    # given
    permissions = [AccountPermissions.MANAGE_USERS, OrderPermissions.MANAGE_ORDERS]

    # when
    result = message_one_of_permissions_required(permissions)

    # then
    assert "MANAGE_USERS" in result
    assert "MANAGE_ORDERS" in result
    assert "Requires one of the following permissions" in result


def test_has_one_of_permissions_returns_true_with_empty_perms():
    # when
    result = has_one_of_permissions(None, [])

    # then
    assert result is True


def test_has_one_of_permissions_returns_false_with_no_requestor():
    # when
    result = has_one_of_permissions(None, [AccountPermissions.MANAGE_USERS])

    # then
    assert result is False


def test_permission_required_returns_false_with_none_requestor():
    # when
    result = permission_required(None, [AccountPermissions.MANAGE_USERS])

    # then
    assert result is False
