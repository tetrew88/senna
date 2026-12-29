"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedDisableUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableUser
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateError",
        "event": "failed disable user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable user error",
        "classDescription": "class contained all basic information/functinality of a failed disable user error"
    }
