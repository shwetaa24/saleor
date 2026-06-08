from ..models import SeoModelTranslation, SeoModelTranslationWithSlug


class ConcreteSeoTranslation(SeoModelTranslation):
    """Non-abstract subclass for testing."""

    class Meta:
        abstract = True


class ConcreteSeoTranslationWithSlug(SeoModelTranslationWithSlug):
    """Non-abstract subclass for testing."""

    class Meta:
        abstract = True


def test_seo_model_translation_get_translated_keys():
    # given
    obj = ConcreteSeoTranslation.__new__(ConcreteSeoTranslation)
    obj.seo_title = "Test Title"
    obj.seo_description = "Test Description"

    # when
    result = obj.get_translated_keys()

    # then
    assert result == {
        "seo_title": "Test Title",
        "seo_description": "Test Description",
    }


def test_seo_model_translation_get_translated_keys_with_none():
    # given
    obj = ConcreteSeoTranslation.__new__(ConcreteSeoTranslation)
    obj.seo_title = None
    obj.seo_description = None

    # when
    result = obj.get_translated_keys()

    # then
    assert result == {
        "seo_title": None,
        "seo_description": None,
    }


def test_seo_model_translation_with_slug_get_translated_keys():
    # given
    obj = ConcreteSeoTranslationWithSlug.__new__(ConcreteSeoTranslationWithSlug)
    obj.seo_title = "Title"
    obj.seo_description = "Description"
    obj.slug = "my-slug"

    # when
    result = obj.get_translated_keys()

    # then
    assert result == {
        "seo_title": "Title",
        "seo_description": "Description",
        "slug": "my-slug",
    }


def test_seo_model_translation_with_slug_includes_slug_in_keys():
    # given
    obj = ConcreteSeoTranslationWithSlug.__new__(ConcreteSeoTranslationWithSlug)
    obj.seo_title = "T"
    obj.seo_description = "D"
    obj.slug = None

    # when
    result = obj.get_translated_keys()

    # then
    assert "slug" in result
    assert result["slug"] is None
