from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("employees", "0004_removeddeviceuser_backup_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="department",
            name="parent",
            field=models.ForeignKey(
                blank=True,
                help_text="Optional parent department. Leave empty for a top-level department.",
                null=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name="children",
                to="employees.department",
            ),
        ),
    ]
