"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserInactiveError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateError",
        "event": "user inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user inactive error",
        "classDescription": "class contained all basic information/functinality of a user inactive error"
    }
