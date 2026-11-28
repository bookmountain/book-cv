from django.db import migrations, models

PROJECT_CARD_CONTENT = {
    "azure-ai-foundry": ("featured", "3 years on Microsoft's Azure AI front end · unit test coverage above 90%"),
    "zoeandbook": ("featured", "Live shop · 135 API endpoints · 514 automated tests"),
    "ucompass": ("featured", "Team of 4 · built in 33 hours · 55 API endpoints"),
    "microsoft-form-recognizer-toolkit": ("standard", "Shipped fixes to Microsoft's open-source labeling tool"),
    "ai-web-generator": ("standard", "11-step agent workflow · code streams live over SSE"),
    "immi-rank": ("standard", "Live EOI score across 9 points factors · 116 occupations"),
    "learning-platform": ("standard", "Zero runtime npm packages · progress synced across devices"),
    "ai-agent-project": ("learning", "ReAct agent with 7 tools and an MCP server"),
    "microservice-demo-auction-platform": ("learning", "6 services · 10 containers · live bids over SignalR"),
}


def fill_card_content(apps, _schema_editor):
    Project = apps.get_model("portfolio", "Project")
    for slug, (tier, impact) in PROJECT_CARD_CONTENT.items():
        Project.objects.filter(slug=slug).update(tier=tier)
        Project.objects.filter(slug=slug, impact="").update(impact=impact)


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0009_rename_book_sam_to_book_chang"),
    ]

    operations = [
        migrations.AddField(
            model_name="project",
            name="impact",
            field=models.CharField(
                blank=True, help_text="One short result line shown on the project card.", max_length=160
            ),
        ),
        migrations.AddField(
            model_name="project",
            name="tier",
            field=models.CharField(
                choices=[("featured", "Featured"), ("standard", "Standard"), ("learning", "Learning build")],
                default="standard",
                max_length=20,
            ),
        ),
        migrations.RunPython(fill_card_content, migrations.RunPython.noop),
    ]
