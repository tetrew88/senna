"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessOperationEvent
    target = SennaProcessTarget()
    mothers = (ProcessOperationEvent, SennaProcessEvent)
    defaultValues = {
        "processAction": "",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process operation event",
        "classDescription": "class contained all basic information/functinality of all senna process operation event of the core"
    }
