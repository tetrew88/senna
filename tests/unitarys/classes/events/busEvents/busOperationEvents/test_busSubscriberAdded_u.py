"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSubscriberAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSubscriberAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSubscriberAdded
    target = BusTarget()
    mothers = (BusOperationEvent,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "subscribe",
        "eventType": "busOperationEvent",
        "event": "bus subscriber added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus subscriber added event",
        "classDescription": "class contained all basic information/functinality of a bus subscriber added event"
    }
