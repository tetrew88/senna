"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_userLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserLifeCycleEvent
    target = UserTarget()
    mothers = (ClassLifeCycleEvent, UserEvent)
    defaultValues = {
        "eventType": "userLifeCycleEvent",
        "event": "user life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user life cycle event",
        "classDescription": "class contained all basic information/functinality of a user life cycle event"
    }
