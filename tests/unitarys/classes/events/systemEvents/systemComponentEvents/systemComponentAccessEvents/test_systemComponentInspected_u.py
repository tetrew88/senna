"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentInspected
    target = SystemComponentTarget()
    mothers = (SystemComponentAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemComponentAccessEvent",
        "event": "system component inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component inspected event",
        "classDescription": "class contained all basic information/functinality of a system component inspected event"
    }
