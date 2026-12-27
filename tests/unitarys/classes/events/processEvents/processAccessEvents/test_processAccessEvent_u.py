"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessAccessEvent
    target = ProcessTarget()
    mothers = (ClassAccessEvent, ProcessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "processAccessEvent",
        "event": "process access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process access event",
        "classDescription": "class contained all basic information/functinality of a process access event"
    }
