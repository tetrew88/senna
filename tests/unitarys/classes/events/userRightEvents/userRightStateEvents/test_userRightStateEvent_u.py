"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightStateEvent
    target = UserRightTarget()
    mothers = (ClassStateEvent, UserRightEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userRightStateEvent",
        "event": "user right state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right state event",
        "classDescription": "class contained all basic information/functinality of a user right state event"
    }
