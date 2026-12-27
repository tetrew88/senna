"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemAccessEvent
    target = SystemTarget()
    mothers = (ClassAccessEvent, SystemEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemAccessEvent",
        "event": "system access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system access event",
        "classDescription": "class contained all basic information/functinality of a system access event"
    }
