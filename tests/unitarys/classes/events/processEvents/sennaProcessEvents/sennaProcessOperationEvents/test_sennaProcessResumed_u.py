"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessResumed import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessResumed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessResumed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessResumed
    target = SennaProcessTarget()
    mothers = (ProcessResumed, SennaProcessOperationEvent)
    defaultValues = {
        "processAction": "resume",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process resumed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process resumed event",
        "classDescription": "class contained all basic information/functinality of a senna process resumed event"
    }
