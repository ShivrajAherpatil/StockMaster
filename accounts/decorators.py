from django.contrib.auth.decorators import user_passes_test


def admin_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and (
            user.is_superuser or user.role == 'ADMIN'
        )
    )(view_func)


def manager_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and (
            user.is_superuser or user.role in ['ADMIN', 'MANAGER']
        )
    )(view_func)


def staff_required(view_func):
    return user_passes_test(
        lambda user: user.is_authenticated and (
            user.is_superuser or user.role in ['ADMIN', 'MANAGER', 'STAFF']
        )
    )(view_func)