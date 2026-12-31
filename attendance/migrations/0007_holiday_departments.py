from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("attendance", "0006_shift_departments"),
        ("employees", "0005_department_parent"),
    ]

    operations = [
        migrations.AddField(
            model_name="holiday",
            name="departments",
            field=models.ManyToManyField(
                blank=True,
                help_text="Leave empty for a company-wide holiday. Selected departments include all subdepartments.",
                related_name="holidays",
                to="employees.department",
            ),
        ),
    ]
