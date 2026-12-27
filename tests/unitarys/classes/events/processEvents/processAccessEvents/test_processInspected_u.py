"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_processInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessInspected
    target = ProcessTarget()
    mothers = (ProcessAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processAccessEvent",
        "event": "process inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process inspected event",
        "classDescription": "class contained all basic information/functinality of a process inspected event"
    }
