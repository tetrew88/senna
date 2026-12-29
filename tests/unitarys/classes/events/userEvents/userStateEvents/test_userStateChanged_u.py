"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserStateChanged
    target = UserTarget()
    mothers = (UserStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userStateEvent",
        "event": "user state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user state changed event",
        "classDescription": "class contained all basic information/functinality of a user state changed event"
    }
