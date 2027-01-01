"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightLocked
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateEvent",
        "event": "user right locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right locked event",
        "classDescription": "class contained all basic information/functinality of a user right locked event"
    }
