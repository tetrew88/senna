"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightInactiveError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateError",
        "event": "user right inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user right inactive error",
        "classDescription": "class contained all basic information/functinality of a user right inactive error"
    }
