"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStopped
    target = SennaProcessTarget()
    mothers = (ProcessStopped, SennaProcessOperationEvent)
    defaultValues = {
        "processAction": "stop",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process stopped event",
        "classDescription": "class contained all basic information/functinality of a senna process stopped event"
    }
