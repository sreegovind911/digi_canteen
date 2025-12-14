from django.contrib.auth.decorators import user_passes_test

def staff_required(function=None, redirect_field_name=None, login_url='login'):
    '''
    Decorator for views that checks that the user is logged in and is a staff member or admin,
    redirecting to the login page if necessary.
    '''
    actual_decorator = user_passes_test(
        lambda u: u.is_active and (u.role == 'staff' or u.role == 'admin'),
        redirect_field_name=redirect_field_name,
        login_url=login_url
    )
    if function:
        return actual_decorator(function)
    return actual_decorator

def admin_required(function=None, redirect_field_name=None, login_url='login'):
    '''
    Decorator for views that checks that the user is logged in and is an admin,
    redirecting to the login page if necessary.
    '''
    actual_decorator = user_passes_test(
        lambda u: u.is_active and u.role == 'admin',
        redirect_field_name=redirect_field_name,
        login_url=login_url
    )
    if function:
        return actual_decorator(function)
    return actual_decorator
