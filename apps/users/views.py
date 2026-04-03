from rest_framework.generics import CreateAPIView, GenericAPIView, RetrieveUpdateAPIView


class RegisterAPIView(CreateAPIView):
    """POST /api/v1/users/register/ — Register a new user."""
    pass


class LoginAPIView(GenericAPIView):
    """POST /api/v1/users/login/ — Authenticate user and return JWT tokens."""
    pass


class LogoutAPIView(GenericAPIView):
    """POST /api/v1/users/logout/ — Blacklist refresh token."""
    pass


class ProfileAPIView(RetrieveUpdateAPIView):
    """GET/PUT/PATCH /api/v1/users/profile/ — Retrieve or update current user profile."""
    pass


class PasswordResetRequestAPIView(GenericAPIView):
    """POST /api/v1/users/password-reset/ — Request a password reset email."""
    pass


class PasswordResetConfirmAPIView(GenericAPIView):
    """POST /api/v1/users/password-reset/confirm/ — Confirm password reset with token."""
    pass
