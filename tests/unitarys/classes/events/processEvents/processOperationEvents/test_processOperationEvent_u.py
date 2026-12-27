"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_processOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessOperationEvent
    target = ProcessTarget()
    mothers = (ProcessEvent,)
    defaultValues = {
        "processAction": "",
        "eventType": "processOperationEvent",
        "event": "process operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process operation event",
        "classDescription": "class contained all basic information/functinality of all process operation event of the core"
    }
