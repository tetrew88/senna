"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightStateChanged
    target = UserRightTarget()
    mothers = (UserRightStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userRightStateEvent",
        "event": "user right state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right state changed event",
        "classDescription": "class contained all basic information/functinality of a user right state changed event"
    }
