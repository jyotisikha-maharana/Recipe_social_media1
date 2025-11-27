# Token authentication utilities
# Can be extended for custom token generation if needed

from rest_framework.authtoken.models import Token


def get_or_create_token(user):
    """Get or create a token for a user"""
    token, created = Token.objects.get_or_create(user=user)
    return token

