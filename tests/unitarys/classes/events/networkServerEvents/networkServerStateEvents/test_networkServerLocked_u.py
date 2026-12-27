"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerLocked
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateEvent",
        "event": "network server locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server locked event",
        "classDescription": "class contained all basic information/functinality of a network server locked event"
    }
