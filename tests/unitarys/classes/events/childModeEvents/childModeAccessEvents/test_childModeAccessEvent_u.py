"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeAccessEvent
    target = ChildModeTarget()
    mothers = (ClassAccessEvent, ChildModeEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "childModeAccessEvent",
        "event": "child mode access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode access event",
        "classDescription": "class contained all basic information/functinality of a child mode access event"
    }
