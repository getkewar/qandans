from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Notification


# show all notifications for logged-in user
@login_required
def notifications_list(request):

    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')

    # mark notifications as read
    notifications.update(is_read=True)

    context = {
        'notifications': notifications
    }

    return render(request, 'notifications/notifications.html', context)