"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightExpired
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "eventType": "userRightLifeCycleEvent",
        "event": "user right expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right expired event",
        "classDescription": "class contained all basic information/functinality of a user right expired event"
    }
