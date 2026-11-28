from django.db import migrations, models

# Pinned projects come first in this order, then the rest.
PROJECT_ORDER = [
    ("ai-agent-project", "featured"),
    ("ai-web-generator", "featured"),
    ("azure-ai-foundry", "featured"),
    ("microsoft-form-recognizer-toolkit", "featured"),
    ("zoeandbook", "standard"),
    ("ucompass", "standard"),
    ("immi-rank", "standard"),
    ("learning-platform", "standard"),
    ("microservice-demo-auction-platform", "standard"),
]


def pin_projects(apps, _schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(tier="learning").update(tier="standard")
    for sort_order, (slug, tier) in enumerate(PROJECT_ORDER, start=1):
        Project.objects.filter(slug=slug).update(tier=tier, sort_order=sort_order)


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0011_add_algorithm_and_interview_books"),
    ]

    operations = [
        migrations.RunPython(pin_projects, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="project",
            name="tier",
            field=models.CharField(
                choices=[("featured", "Featured"), ("standard", "Standard")], default="standard", max_length=20
            ),
        ),
    ]
