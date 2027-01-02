"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeConformityChecked
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateEvent",
        "event": "child mode conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode conformity checked event",
        "classDescription": "class contained all basic information/functinality of a child mode conformity checked event"
    }
