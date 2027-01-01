"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightNotFound
    target = UserRightTarget()
    mothers = (UserRightOperationError,)
    defaultValues = {
        "userRightAction": "search",
        "eventType": "userRightOperationError",
        "event": "user right not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of user right not found error",
        "classDescription": "class contained all basic information/functinality of a user right not found error"
    }
