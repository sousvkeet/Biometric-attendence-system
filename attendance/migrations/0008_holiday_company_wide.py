from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("attendance", "0007_holiday_departments"),
    ]

    operations = [
        migrations.AddField(
            model_name="holiday",
            name="company_wide",
            field=models.BooleanField(default=True),
        ),
    ]
