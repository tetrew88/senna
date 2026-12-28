"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessEvent
    target = SennaProcessTarget()
    mothers = (ProcessEvent,)
    defaultValues = {
        "eventType": "sennaProcessEvent",
        "event": "senna process event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process event",
        "classDescription": "class contained all basic information/functinality of all senna process event of the core"
    }
