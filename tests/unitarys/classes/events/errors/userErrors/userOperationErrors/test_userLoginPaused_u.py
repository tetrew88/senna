"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLoginPaused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLoginPaused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLoginPaused
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "userAction": "login",
        "eventType": "userOperationError",
        "event": "user login paused",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of user login paused error",
        "classDescription": "class contained all basic information/functinality of a user login paused error"
    }
