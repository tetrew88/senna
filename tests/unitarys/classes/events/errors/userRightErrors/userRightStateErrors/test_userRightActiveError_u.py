"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightActiveError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateError",
        "event": "user right active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user right active error",
        "classDescription": "class contained all basic information/functinality of a user right active error"
    }
