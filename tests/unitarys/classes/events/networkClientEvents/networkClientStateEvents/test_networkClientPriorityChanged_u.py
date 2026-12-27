"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientPriorityChanged
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "networkClientStateEvent",
        "event": "network client priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client priority changed event",
        "classDescription": "class contained all basic information/functinality of a network client priority changed event"
    }
