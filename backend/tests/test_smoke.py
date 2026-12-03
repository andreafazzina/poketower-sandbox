import poketower


def test_package_is_importable() -> None:
    # Arrange
    expected_name = "poketower"

    # Act
    name = poketower.__name__

    # Assert
    assert name == expected_name
