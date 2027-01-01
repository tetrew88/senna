"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserRightPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserRightPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserRightPriority
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userRightStateError",
        "event": "failed change user right priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user right priority error",
        "classDescription": "class contained all basic information/functinality of a failed change user right priority error"
    }
