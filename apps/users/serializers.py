from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    """Validates registration input: username, email, password, confirm_password."""
    pass


class LoginSerializer(serializers.Serializer):
    """Validates login credentials: email, password."""
    pass


class LogoutSerializer(serializers.Serializer):
    """Accepts a refresh token for blacklisting."""
    pass


class ProfileSerializer(serializers.ModelSerializer):
    """Serializes user profile for read and update."""
    pass


class PasswordResetRequestSerializer(serializers.Serializer):
    """Validates password reset request: email."""
    pass


class PasswordResetConfirmSerializer(serializers.Serializer):
    """Validates password reset confirmation: token, new_password, confirm_password."""
    pass
