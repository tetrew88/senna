"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostInspected
    target = SennaHostTarget()
    mothers = (HostInspected, SennaHostAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "sennaHostAccessEvent",
        "event": "senna host inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host inspected event",
        "classDescription": "class contained all basic information/functinality of a senna host inspected event"
    }
