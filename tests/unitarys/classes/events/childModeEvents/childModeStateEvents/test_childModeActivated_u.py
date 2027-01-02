"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeActivated
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateEvent",
        "event": "child mode activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode activated event",
        "classDescription": "class contained all basic information/functinality of a child mode activated event"
    }
