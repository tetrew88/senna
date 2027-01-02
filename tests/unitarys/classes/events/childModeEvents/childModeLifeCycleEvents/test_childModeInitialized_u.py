"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeInitialized
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode initialized event",
        "classDescription": "class contained all basic information/functinality of a child mode initialized event"
    }
