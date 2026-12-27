"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerActivated
    target = NetworkServerTarget()
    mothers = (NetworkServerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "networkServerStateEvent",
        "event": "network server activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server activated event",
        "classDescription": "class contained all basic information/functinality of a network server activated event"
    }
