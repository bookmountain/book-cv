from django.db import migrations

OLD_LINKEDIN = "https://linkedin.com/in/book-sam-603004169"
NEW_LINKEDIN = "https://linkedin.com/in/book-chang-603004169"


def rename_to_chang(apps, _schema_editor):
    SiteProfile = apps.get_model("portfolio", "SiteProfile")
    Project = apps.get_model("portfolio", "Project")
    ProjectScreenshot = apps.get_model("portfolio", "ProjectScreenshot")

    SiteProfile.objects.filter(full_name="Book Sam").update(full_name="Book Chang")
    SiteProfile.objects.filter(linkedin_url=OLD_LINKEDIN).update(linkedin_url=NEW_LINKEDIN)
    Project.objects.filter(title="Book Sam Portfolio").update(title="Book Chang Portfolio")
    ProjectScreenshot.objects.filter(alt_text="Book Sam portfolio page structure preview").update(
        alt_text="Book Chang portfolio page structure preview"
    )


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0008_writingentry_cover_writingasset"),
    ]

    operations = [
        migrations.RunPython(rename_to_chang, migrations.RunPython.noop),
    ]
