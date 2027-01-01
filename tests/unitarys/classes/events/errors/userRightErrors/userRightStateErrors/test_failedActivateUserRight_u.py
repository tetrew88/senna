"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedActivateUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateUserRight
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateError",
        "event": "failed activate user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate user right error",
        "classDescription": "class contained all basic information/functinality of a failed activate user right error"
    }
