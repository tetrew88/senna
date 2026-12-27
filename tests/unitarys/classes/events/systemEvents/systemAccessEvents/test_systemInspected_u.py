"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemInspected
    target = SystemTarget()
    mothers = (SystemAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemAccessEvent",
        "event": "system inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system inspected event",
        "classDescription": "class contained all basic information/functinality of a system inspected event"
    }
