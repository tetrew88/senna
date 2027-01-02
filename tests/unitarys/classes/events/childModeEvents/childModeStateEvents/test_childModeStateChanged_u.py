"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeStateChanged
    target = ChildModeTarget()
    mothers = (ChildModeStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "childModeStateEvent",
        "event": "child mode state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode state changed event",
        "classDescription": "class contained all basic information/functinality of a child mode state changed event"
    }
