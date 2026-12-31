from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("attendance", "0005_leavetype_paid_percentage"),
        ("employees", "0005_department_parent"),
    ]

    operations = [
        migrations.AddField(
            model_name="shift",
            name="departments",
            field=models.ManyToManyField(
                blank=True,
                help_text="Employees in these departments and all their subdepartments use this shift unless they have an individual shift.",
                related_name="shifts",
                to="employees.department",
            ),
        ),
    ]
