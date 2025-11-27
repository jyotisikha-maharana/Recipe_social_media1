from rest_framework.throttling import UserRateThrottle


class UserRoleRateThrottle(UserRateThrottle):
    """Custom throttle based on user role"""
    
    def get_rate(self):
        if not self.request.user or not self.request.user.is_authenticated:
            return '20/min'
        
        if self.request.user.is_seller:
            return '2000/day'
        elif self.request.user.is_customer:
            return '1000/day'
        else:
            return '1000/day'
    
    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            ident = request.user.pk
        else:
            ident = self.get_ident(request)
        
        return self.cache_format % {
            'scope': self.scope,
            'ident': ident
        }

