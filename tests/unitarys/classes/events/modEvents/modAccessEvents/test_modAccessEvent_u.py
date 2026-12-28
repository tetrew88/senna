"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modAccessEvents.modAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModAccessEvent
    target = ModTarget()
    mothers = (ClassAccessEvent, ModEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "modAccessEvent",
        "event": "mod access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod access event",
        "classDescription": "class contained all basic information/functinality of a mod access event"
    }
