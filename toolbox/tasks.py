from datetime import timezone, datetime

from celery import shared_task

from api.models import TokenBlackListModel


@shared_task
def clear_black_list():
    TokenBlackListModel.objects.filter(expires_at__gt=datetime.now(timezone.utc)).delete()
