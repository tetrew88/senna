"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStateEvent
    target = NetworkServerTarget()
    mothers = (ClassStateEvent, NetworkServerEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkServerStateEvent",
        "event": "network server state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server state event",
        "classDescription": "class contained all basic information/functinality of a network server state event"
    }
