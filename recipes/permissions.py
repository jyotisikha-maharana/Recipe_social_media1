from rest_framework import permissions
from accounts.permissions import IsSeller, IsCustomer


class SellerCreateRecipe(IsSeller):
    """Only sellers can create recipes"""
    pass


class CustomerRateOnly(IsCustomer):
    """Only customers can rate recipes"""
    pass

