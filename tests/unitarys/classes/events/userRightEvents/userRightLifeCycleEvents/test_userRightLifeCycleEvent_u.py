"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightLifeCycleEvent
    target = UserRightTarget()
    mothers = (ClassLifeCycleEvent, UserRightEvent)
    defaultValues = {
        "eventType": "userRightLifeCycleEvent",
        "event": "user right life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right life cycle event",
        "classDescription": "class contained all basic information/functinality of a user right life cycle event"
    }
