"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessRestarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessRestarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessRestarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessRestarted
    target = SennaProcessTarget()
    mothers = (ProcessRestarted, SennaProcessOperationEvent)
    defaultValues = {
        "oldProcessPid": -1,
        "processAction": "restart",
        "eventType": "sennaProcessOperationEvent",
        "event": "senna process restarted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process restarted event",
        "classDescription": "class contained all basic information/functinality of a senna process restarted event"
    }
