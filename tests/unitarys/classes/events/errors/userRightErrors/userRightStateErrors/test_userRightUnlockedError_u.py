"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightUnlockedError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateError",
        "event": "user right unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user right unlocked error",
        "classDescription": "class contained all basic information/functinality of a user right unlocked error"
    }
