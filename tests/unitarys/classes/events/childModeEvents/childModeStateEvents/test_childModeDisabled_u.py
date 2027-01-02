"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeDisabled
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateEvent",
        "event": "child mode disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode disabled event",
        "classDescription": "class contained all basic information/functinality of a child mode disabled event"
    }
