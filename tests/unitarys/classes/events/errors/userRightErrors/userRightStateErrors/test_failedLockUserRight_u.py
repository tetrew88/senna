"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedLockUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockUserRight
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateError",
        "event": "failed lock user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock user right error",
        "classDescription": "class contained all basic information/functinality of a failed lock user right error"
    }
