"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserStateEvent
    target = UserTarget()
    mothers = (ClassStateEvent, UserEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userStateEvent",
        "event": "user state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user state event",
        "classDescription": "class contained all basic information/functinality of a user state event"
    }
