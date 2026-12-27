"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessEvent
    target = ProcessTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "processEvent",
        "event": "process event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process event",
        "classDescription": "class contained all basic information/functinality of all process event of the core"
    }
