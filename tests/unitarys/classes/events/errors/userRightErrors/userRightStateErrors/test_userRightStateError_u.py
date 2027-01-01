"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightStateError
    target = UserRightTarget()
    mothers = (ClassStateError, UserRightError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userRightStateError",
        "event": "user right state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right state error",
        "classDescription": "class contained all basic information/functinality of all user right state error of the core"
    }
