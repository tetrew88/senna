"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.userRightRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightRefused
    target = UserRightTarget()
    mothers = (UserRightOperationError,)
    defaultValues = {
        "refusedUserName": "",
        "refusedUserCategory": "",
        "userRightAction": "check",
        "eventType": "userRightOperationError",
        "event": "user right refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user right refused error",
        "classDescription": "class contained all basic information/functinality of a user right refused error"
    }
