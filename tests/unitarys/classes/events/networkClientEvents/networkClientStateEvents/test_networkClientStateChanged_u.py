"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStateChanged
    target = NetworkClientTarget()
    mothers = (NetworkClientStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "networkClientStateEvent",
        "event": "network client state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client state changed event",
        "classDescription": "class contained all basic information/functinality of a network client state changed event"
    }
