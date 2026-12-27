"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStopped
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "processAction": "stop",
        "eventType": "processOperationEvent",
        "event": "process stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process stopped event",
        "classDescription": "class contained all basic information/functinality of a process stopped event"
    }
