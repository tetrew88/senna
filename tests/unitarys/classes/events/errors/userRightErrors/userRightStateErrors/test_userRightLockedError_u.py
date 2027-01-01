"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.userRightLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightLockedError
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateError",
        "event": "user right locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of user right locked error",
        "classDescription": "class contained all basic information/functinality of a user right locked error"
    }
