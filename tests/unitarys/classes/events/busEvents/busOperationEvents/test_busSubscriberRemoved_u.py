"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busSubscriberRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSubscriberRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSubscriberRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSubscriberRemoved
    target = BusTarget()
    mothers = (BusOperationEvent,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "unsubscribe",
        "eventType": "busOperationEvent",
        "event": "bus subscriber removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus subscriber removed event",
        "classDescription": "class contained all basic information/functinality of a bus subscriber removed event"
    }
