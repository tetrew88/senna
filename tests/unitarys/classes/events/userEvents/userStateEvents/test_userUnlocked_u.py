"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserUnlocked
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userStateEvent",
        "event": "user unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user unlocked event",
        "classDescription": "class contained all basic information/functinality of a user unlocked event"
    }
