"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStateEvent
    target = NetworkClientTarget()
    mothers = (ClassStateEvent, NetworkClientEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkClientStateEvent",
        "event": "network client state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client state event",
        "classDescription": "class contained all basic information/functinality of a network client state event"
    }
