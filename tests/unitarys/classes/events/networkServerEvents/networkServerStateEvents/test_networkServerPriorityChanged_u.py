"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerPriorityChanged
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkServerStateEvent",
        "event": "network server priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server priority changed event",
        "classDescription": "class contained all basic information/functinality of a network server priority changed event"
    }
