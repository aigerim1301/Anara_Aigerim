# Generated data migration to attach demo images to listings without photos

import sys

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.db import migrations

from market.management.commands.seed_demo import make_image


def seed_listing_images(apps, schema_editor):
    if "test" in sys.argv:
        return
    Listing = apps.get_model("market", "Listing")
    ListingImage = apps.get_model("market", "ListingImage")

    listings_without_images = Listing.objects.filter(images__isnull=True).select_related("category")
    for listing in listings_without_images:
        slug = listing.category.slug if listing.category else "other"
        count = 1 + (listing.pk % 2)
        for pos in range(count):
            rel_path = f"listings/demo_{listing.pk}_{pos}.jpg"
            if not default_storage.exists(rel_path):
                data = make_image(listing.title, slug, pos)
                rel_path = default_storage.save(rel_path, ContentFile(data))
            ListingImage.objects.create(listing=listing, position=pos, image=rel_path)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("market", "0004_auto_seed_data"),
    ]

    operations = [
        migrations.RunPython(seed_listing_images, noop),
    ]

