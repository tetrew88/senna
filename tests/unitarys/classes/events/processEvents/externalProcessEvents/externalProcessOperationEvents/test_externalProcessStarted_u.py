"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessOperationEvents.externalProcessStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStarted
    target = ExternalProcessTarget()
    mothers = (ProcessStarted, ExternalProcessOperationEvent)
    defaultValues = {
        "processAction": "start",
        "eventType": "externalProcessOperationEvent",
        "event": "external process started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process started event",
        "classDescription": "class contained all basic information/functinality of an external process started event"
    }
