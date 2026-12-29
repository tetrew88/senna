"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserPriorityChanged
    target = UserTarget()
    mothers = (UserStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userStateEvent",
        "event": "user priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user priority changed event",
        "classDescription": "class contained all basic information/functinality of a user priority changed event"
    }
