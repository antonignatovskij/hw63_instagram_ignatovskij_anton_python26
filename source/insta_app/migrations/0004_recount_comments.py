from django.db import migrations, models
from django.db.models.functions import Coalesce


def recount_comments(apps, schema_editor):
    publication = apps.get_model("insta_app", "Publication")
    comment = apps.get_model("insta_app", "Comment")
    database = schema_editor.connection.alias
    totals = (
        comment.objects.using(database)
        .filter(publication_id=models.OuterRef("pk"))
        .order_by()
        .values("publication_id")
        .annotate(total=models.Count("pk"))
        .values("total")
    )
    publication.objects.using(database).update(
        comments_counter=Coalesce(models.Subquery(totals), 0),
    )


class Migration(migrations.Migration):
    dependencies = [("insta_app", "0003_comment")]

    operations = [
        migrations.RunPython(recount_comments, migrations.RunPython.noop),
    ]
