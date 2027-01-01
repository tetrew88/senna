"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedUnlockUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockUserRight
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateError",
        "event": "failed unlock user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock user right error",
        "classDescription": "class contained all basic information/functinality of a failed unlock user right error"
    }
