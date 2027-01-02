"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModePriorityChanged
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "childModeStateEvent",
        "event": "child mode priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode priority changed event",
        "classDescription": "class contained all basic information/functinality of a child mode priority changed event"
    }
