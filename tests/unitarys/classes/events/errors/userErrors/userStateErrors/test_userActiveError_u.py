"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserActiveError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateError",
        "event": "user active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user active error",
        "classDescription": "class contained all basic information/functinality of a user active error"
    }
