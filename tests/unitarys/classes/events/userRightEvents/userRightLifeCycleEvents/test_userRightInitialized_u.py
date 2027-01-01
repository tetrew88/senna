"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightInitialized
    target = UserRightTarget()
    mothers = (UserRightLifeCycleEvent,)
    defaultValues = {
        "eventType": "userRightLifeCycleEvent",
        "event": "user right initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user right initialized event",
        "classDescription": "class contained all basic information/functinality of a user right initialized event"
    }
