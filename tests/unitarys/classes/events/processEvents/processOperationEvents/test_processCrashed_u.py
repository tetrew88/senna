"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processCrashed import *
from tests.commons.commonTargetEventTests_u import *

class Test_processCrashed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessCrashed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessCrashed
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "exitCode": 0,
        "processAction": "",
        "eventType": "processOperationEvent",
        "event": "process crashed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process crashed event",
        "classDescription": "class contained all basic information/functinality of a process crashed event"
    }
