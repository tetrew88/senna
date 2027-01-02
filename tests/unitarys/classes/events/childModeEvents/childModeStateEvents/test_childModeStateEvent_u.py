"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeStateEvent
    target = ChildModeTarget()
    mothers = (ClassStateEvent, ChildModeEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "childModeStateEvent",
        "event": "child mode state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode state event",
        "classDescription": "class contained all basic information/functinality of a child mode state event"
    }
