"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeFinished import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTimeFinished_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTimeFinished

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTimeFinished
    target = ChildModeTarget()
    mothers = (ChildModeOperationEvent,)
    defaultValues = {
        "childModeAction": "finishTime",
        "eventType": "childModeOperationEvent",
        "event": "child mode time finished",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode time finished event",
        "classDescription": "class contained all basic information/functinality of a child mode time finished event"
    }
