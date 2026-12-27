"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerClientDisconnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerClientDisconnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerClientDisconnected
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationEvent,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "disconnect",
        "eventType": "networkServerOperationEvent",
        "event": "network server client disconnected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server client disconnected event",
        "classDescription": "class contained all basic information/functinality of a network server client disconnected event"
    }
