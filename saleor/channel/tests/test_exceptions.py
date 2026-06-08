from ..exceptions import ChannelNotDefined, NoDefaultChannel


def test_channel_not_defined_default_message():
    # when
    exc = ChannelNotDefined()

    # then
    assert str(exc) == "More than one channel exists. Specify which channel to use."


def test_channel_not_defined_custom_message():
    # given
    msg = "Custom error message"

    # when
    exc = ChannelNotDefined(msg)

    # then
    assert str(exc) == msg


def test_no_default_channel_default_message():
    # when
    exc = NoDefaultChannel()

    # then
    assert str(exc) == "A default channel does not exist."


def test_no_default_channel_custom_message():
    # given
    msg = "No channels configured"

    # when
    exc = NoDefaultChannel(msg)

    # then
    assert str(exc) == msg
