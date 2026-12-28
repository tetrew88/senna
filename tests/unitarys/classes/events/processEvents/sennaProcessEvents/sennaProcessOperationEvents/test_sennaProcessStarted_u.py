"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStarted
    target = SennaProcessTarget()
    mothers = (ProcessStarted, SennaProcessOperationEvent)
    defaultValues = {
        "processAction": "start",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process started event",
        "classDescription": "class contained all basic information/functinality of a senna process started event"
    }
