"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeInspected
    target = ChildModeTarget()
    mothers = (ChildModeAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "childModeAccessEvent",
        "event": "child mode inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode inspected event",
        "classDescription": "class contained all basic information/functinality of a child mode inspected event"
    }
