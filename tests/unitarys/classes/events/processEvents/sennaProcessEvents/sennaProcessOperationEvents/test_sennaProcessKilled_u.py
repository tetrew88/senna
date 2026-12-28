"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessKilled import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessKilled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessKilled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessKilled
    target = SennaProcessTarget()
    mothers = (ProcessKilled, SennaProcessOperationEvent)
    defaultValues = {
        "processAction": "kill",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process killed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process killed event",
        "classDescription": "class contained all basic information/functinality of a senna process killed event"
    }
