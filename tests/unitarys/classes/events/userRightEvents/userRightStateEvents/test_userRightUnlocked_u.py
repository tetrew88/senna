"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightUnlocked
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userRightStateEvent",
        "event": "user right unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right unlocked event",
        "classDescription": "class contained all basic information/functinality of a user right unlocked event"
    }
