"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostAccessEvent
    target = SennaHostTarget()
    mothers = (HostAccessEvent, SennaHostEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "sennaHostAccessEvent",
        "event": "senna host access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host access event",
        "classDescription": "class contained all basic information/functinality of a senna host access event"
    }
