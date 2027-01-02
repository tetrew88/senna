"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceAccessEvent
    target = InterfaceTarget()
    mothers = (ClassAccessEvent, InterfaceEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "interfaceAccessEvent",
        "event": "interface access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface access event",
        "classDescription": "class contained all basic information/functinality of an interface access event"
    }
