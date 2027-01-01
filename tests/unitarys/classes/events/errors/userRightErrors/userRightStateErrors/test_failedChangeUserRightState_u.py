"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserRightState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserRightState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserRightState
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userRightStateError",
        "event": "failed change user right state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user right state error",
        "classDescription": "class contained all basic information/functinality of a failed change user right state error"
    }
