"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerDisabled
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "networkServerStateEvent",
        "event": "network server disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server disabled event",
        "classDescription": "class contained all basic information/functinality of a network server disabled event"
    }
