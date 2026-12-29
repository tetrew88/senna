"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_userNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserNotFound
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "search",
        "eventType": "userOperationError",
        "event": "user not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of user not found error",
        "classDescription": "class contained all basic information/functinality of a user not found error"
    }
