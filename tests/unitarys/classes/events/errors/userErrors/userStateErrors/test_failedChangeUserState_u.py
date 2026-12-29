"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserState
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userStateError",
        "event": "failed change user state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user state error",
        "classDescription": "class contained all basic information/functinality of a failed change user state error"
    }
