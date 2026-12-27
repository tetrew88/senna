"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processRestarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processRestarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessRestarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessRestarted
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "oldProcessPid": -1,
        "processAction": "restart",
        "eventType": "processOperationEvent",
        "event": "process restarted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process restarted event",
        "classDescription": "class contained all basic information/functinality of a process restarted event"
    }
