"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_busInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusInspected
    target = BusTarget()
    mothers = (BusAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "busAccessEvent",
        "event": "bus inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus inspected event",
        "classDescription": "class contained all basic information/functinality of a bus inspected event"
    }
