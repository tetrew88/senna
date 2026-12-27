"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAccessEvent
    target = SystemComponentTarget()
    mothers = (ClassAccessEvent, SystemComponentEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemComponentAccessEvent",
        "event": "system component access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component access event",
        "classDescription": "class contained all basic information/functinality of a system component access event"
    }
