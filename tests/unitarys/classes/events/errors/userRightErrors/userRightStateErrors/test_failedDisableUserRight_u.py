"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedDisableUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableUserRight
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateError",
        "event": "failed disable user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable user right error",
        "classDescription": "class contained all basic information/functinality of a failed disable user right error"
    }
