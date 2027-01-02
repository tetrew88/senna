"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeExpired
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode expired event",
        "classDescription": "class contained all basic information/functinality of a child mode expired event"
    }
