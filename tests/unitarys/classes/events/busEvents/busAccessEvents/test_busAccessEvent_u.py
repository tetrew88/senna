"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusAccessEvent
    target = BusTarget()
    mothers = (ClassAccessEvent, BusEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "busAccessEvent",
        "event": "bus access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus access event",
        "classDescription": "class contained all basic information/functinality of a bus access event"
    }
