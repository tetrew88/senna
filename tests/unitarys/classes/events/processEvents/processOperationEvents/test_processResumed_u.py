"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processResumed import *
from tests.commons.commonTargetEventTests_u import *

class Test_processResumed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessResumed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessResumed
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "processAction": "resume",
        "eventType": "processOperationEvent",
        "event": "process resumed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process resumed event",
        "classDescription": "class contained all basic information/functinality of a process resumed event"
    }
