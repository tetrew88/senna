"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedLockUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockUser
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateError",
        "event": "failed lock user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock user error",
        "classDescription": "class contained all basic information/functinality of a failed lock user error"
    }
