"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserInitialized
    target = UserTarget()
    mothers = (UserLifeCycleEvent,)
    defaultValues = {
        "eventType": "userLifeCycleEvent",
        "event": "user initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user initialized event",
        "classDescription": "class contained all basic information/functinality of a user initialized event"
    }
