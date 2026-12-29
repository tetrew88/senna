"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedUnlockUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockUser
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateError",
        "event": "failed unlock user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock user error",
        "classDescription": "class contained all basic information/functinality of a failed unlock user error"
    }
