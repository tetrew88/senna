"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSessionUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSessionUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSessionUnlocked
    target = UserTarget()
    mothers = (UserOperationEvent,)
    defaultValues = {
        "userAction": "session unlocked",
        "eventType": "userOperationEvent",
        "event": "user session unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user session unlocked event",
        "classDescription": "class contained all basic information/functinality of a user session unlocked event"
    }
