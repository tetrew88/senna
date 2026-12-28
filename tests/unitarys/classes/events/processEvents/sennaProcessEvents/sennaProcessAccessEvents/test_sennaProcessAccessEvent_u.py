"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessAccessEvent
    target = SennaProcessTarget()
    mothers = (ProcessAccessEvent, SennaProcessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaProcessAccessEvent",
        "event": "senna process access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process access event",
        "classDescription": "class contained all basic information/functinality of a senna process access event"
    }
