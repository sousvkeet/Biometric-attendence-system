from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0003_systemsetting_time_format"),
    ]

    operations = [
        migrations.AddField(
            model_name="systemsetting",
            name="second_saturday_holiday",
            field=models.BooleanField(
                default=False,
                help_text="Treat the second Saturday of every month as a holiday in attendance reports.",
                verbose_name="Make all second Saturdays holidays",
            ),
        ),
    ]
