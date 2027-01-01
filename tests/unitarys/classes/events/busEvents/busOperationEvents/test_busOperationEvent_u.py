"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusOperationEvent
    target = BusTarget()
    mothers = (BusEvent,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "",
        "eventType": "busOperationEvent",
        "event": "bus operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus operation event",
        "classDescription": "class contained all basic information/functinality of all bus operation event of the core"
    }
