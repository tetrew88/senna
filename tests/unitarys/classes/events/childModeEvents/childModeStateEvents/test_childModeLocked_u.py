"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeLocked
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateEvent",
        "event": "child mode locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode locked event",
        "classDescription": "class contained all basic information/functinality of a child mode locked event"
    }
