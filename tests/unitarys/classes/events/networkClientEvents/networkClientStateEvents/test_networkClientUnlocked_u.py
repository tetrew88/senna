"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientUnlocked
    target = NetworkClientTarget()
    mothers = (NetworkClientStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkClientStateEvent",
        "event": "network client unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client unlocked event",
        "classDescription": "class contained all basic information/functinality of a network client unlocked event"
    }
