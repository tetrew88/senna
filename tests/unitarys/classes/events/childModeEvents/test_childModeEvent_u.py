"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeEvent
    target = ChildModeTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "childModeEvent",
        "event": "child mode event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode event",
        "classDescription": "class contained all basic information/functinality of all child mode event of the core"
    }
