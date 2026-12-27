"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStateChanged
    target = NetworkServerTarget()
    mothers = (NetworkServerStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkServerStateEvent",
        "event": "network server state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server state changed event",
        "classDescription": "class contained all basic information/functinality of a network server state changed event"
    }
