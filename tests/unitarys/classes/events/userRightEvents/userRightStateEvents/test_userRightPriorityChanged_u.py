"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightPriorityChanged
    target = UserRightTarget()
    mothers = (UserRightStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userRightStateEvent",
        "event": "user right priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right priority changed event",
        "classDescription": "class contained all basic information/functinality of a user right priority changed event"
    }
