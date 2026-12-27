"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processSuspended import *
from tests.commons.commonTargetEventTests_u import *

class Test_processSuspended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessSuspended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessSuspended
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "processAction": "suspend",
        "eventType": "processOperationEvent",
        "event": "process suspended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process suspended event",
        "classDescription": "class contained all basic information/functinality of a process suspended event"
    }
