"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeLifeCycleEvent
    target = ChildModeTarget()
    mothers = (ClassLifeCycleEvent, ChildModeEvent)
    defaultValues = {
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode life cycle event",
        "classDescription": "class contained all basic information/functinality of a child mode life cycle event"
    }
