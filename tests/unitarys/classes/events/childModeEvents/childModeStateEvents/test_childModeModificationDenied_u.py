"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeModificationDenied
    target = ChildModeTarget()
    mothers = (ChildModeStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "childModeStateEvent",
        "event": "child mode modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of child mode modification denied event",
        "classDescription": "class contained all basic information/functinality of a child mode modification denied event"
    }
