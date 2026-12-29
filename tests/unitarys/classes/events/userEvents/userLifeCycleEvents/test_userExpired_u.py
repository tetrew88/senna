"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_userExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserExpired
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "eventType": "userLifeCycleEvent",
        "event": "user expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user expired event",
        "classDescription": "class contained all basic information/functinality of a user expired event"
    }
