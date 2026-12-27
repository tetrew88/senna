"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStarted
    target = ProcessTarget()
    mothers = (ProcessOperationEvent,)
    defaultValues = {
        "processAction": "start",
        "eventType": "processOperationEvent",
        "event": "process started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process started event",
        "classDescription": "class contained all basic information/functinality of a process started event"
    }
