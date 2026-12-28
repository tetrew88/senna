"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessInspected
    target = SennaProcessTarget()
    mothers = (ProcessInspected, SennaProcessAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "sennaProcessAccessEvent",
        "event": "senna process inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process inspected event",
        "classDescription": "class contained all basic information/functinality of a senna process inspected event"
    }
