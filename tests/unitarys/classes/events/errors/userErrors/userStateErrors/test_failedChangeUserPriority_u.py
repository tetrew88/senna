"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserPriority
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userStateError",
        "event": "failed change user priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user priority error",
        "classDescription": "class contained all basic information/functinality of a failed change user priority error"
    }
