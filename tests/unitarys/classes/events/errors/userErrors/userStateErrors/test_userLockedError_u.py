"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.userLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLockedError
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateError",
        "event": "user locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of user locked error",
        "classDescription": "class contained all basic information/functinality of a user locked error"
    }
