"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedActivateUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateUser
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateError",
        "event": "failed activate user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate user error",
        "classDescription": "class contained all basic information/functinality of a failed activate user error"
    }
