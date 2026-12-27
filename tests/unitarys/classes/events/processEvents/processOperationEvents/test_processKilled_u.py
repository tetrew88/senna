"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processKilled import *
from tests.commons.commonTargetEventTests_u import *

class Test_processKilled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessKilled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessKilled
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "processAction": "kill",
        "eventType": "processOperationEvent",
        "event": "process killed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process killed event",
        "classDescription": "class contained all basic information/functinality of a process killed event"
    }
