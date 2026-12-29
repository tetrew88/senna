"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserUnlockedError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateError",
        "event": "user unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user unlocked error",
        "classDescription": "class contained all basic information/functinality of a user unlocked error"
    }
