"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerUnlocked
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateEvent",
        "event": "network server unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server unlocked event",
        "classDescription": "class contained all basic information/functinality of a network server unlocked event"
    }
