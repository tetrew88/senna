"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStopped
    target = BusTarget()
    mothers = (BusOperationEvent,)
    defaultValues = {
        "busSubscriberName": "",
        "busAction": "stop",
        "eventType": "busOperationEvent",
        "event": "bus stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus stopped event",
        "classDescription": "class contained all basic information/functinality of a bus stopped event"
    }
