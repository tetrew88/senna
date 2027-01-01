"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStarted
    target = BusTarget()
    mothers = (BusOperationEvent,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "start",
        "eventType": "busOperationEvent",
        "event": "bus started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus started event",
        "classDescription": "class contained all basic information/functinality of a bus started event"
    }
