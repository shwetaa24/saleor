from unittest.mock import Mock

from ..auth_filters import (
    AUTHORIZATION_FILTER_MAP,
    AuthorizationFilters,
    is_app,
    is_staff_user,
    is_user,
    resolve_authorization_filter_fn,
)


def test_is_app_returns_true_when_app_present():
    # given
    context = Mock()
    context.app = Mock()

    # when
    result = is_app(context)

    # then
    assert result is True


def test_is_app_returns_false_when_app_is_none():
    # given
    context = Mock()
    context.app = None

    # when
    result = is_app(context)

    # then
    assert result is False


def test_is_user_returns_true_when_active_user():
    # given
    context = Mock()
    context.user = Mock(is_active=True)

    # when
    result = is_user(context)

    # then
    assert result is True


def test_is_user_returns_false_when_inactive_user():
    # given
    context = Mock()
    context.user = Mock(is_active=False)

    # when
    result = is_user(context)

    # then
    assert result is False


def test_is_user_returns_false_when_user_is_none():
    # given
    context = Mock()
    context.user = None

    # when
    result = is_user(context)

    # then
    assert not result


def test_is_staff_user_returns_true_for_active_staff():
    # given
    context = Mock()
    context.user = Mock(is_active=True, is_staff=True)

    # when
    result = is_staff_user(context)

    # then
    assert result is True


def test_is_staff_user_returns_false_for_non_staff():
    # given
    context = Mock()
    context.user = Mock(is_active=True, is_staff=False)

    # when
    result = is_staff_user(context)

    # then
    assert result is False


def test_is_staff_user_returns_false_for_inactive_staff():
    # given
    context = Mock()
    context.user = Mock(is_active=False, is_staff=True)

    # when
    result = is_staff_user(context)

    # then
    assert result is False


def test_resolve_authorization_filter_fn_returns_correct_fn():
    # when / then
    assert (
        resolve_authorization_filter_fn(AuthorizationFilters.AUTHENTICATED_APP)
        is is_app
    )
    assert (
        resolve_authorization_filter_fn(AuthorizationFilters.AUTHENTICATED_USER)
        is is_user
    )
    assert (
        resolve_authorization_filter_fn(AuthorizationFilters.AUTHENTICATED_STAFF_USER)
        is is_staff_user
    )


def test_resolve_authorization_filter_fn_returns_none_for_owner():
    # when
    result = resolve_authorization_filter_fn(AuthorizationFilters.OWNER)

    # then
    assert result is None


def test_authorization_filter_map_covers_expected_keys():
    # when / then
    assert AuthorizationFilters.AUTHENTICATED_APP in AUTHORIZATION_FILTER_MAP
    assert AuthorizationFilters.AUTHENTICATED_USER in AUTHORIZATION_FILTER_MAP
    assert AuthorizationFilters.AUTHENTICATED_STAFF_USER in AUTHORIZATION_FILTER_MAP
    assert AuthorizationFilters.OWNER not in AUTHORIZATION_FILTER_MAP
