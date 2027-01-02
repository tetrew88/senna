"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeOperationEvent
    target = ChildModeTarget()
    mothers = (ChildModeEvent,)
    defaultValues = {
        "childModeAction": "",
        "eventType": "childModeOperationEvent",
        "event": "child mode operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode operation event",
        "classDescription": "class contained all basic information/functinality of all child mode operation event of the core"
    }
