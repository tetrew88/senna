"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerClientConnected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerClientConnected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerClientConnected
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationEvent,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "connect",
        "eventType": "networkServerOperationEvent",
        "event": "network server client connected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server client connected event",
        "classDescription": "class contained all basic information/functinality of a network server client connected event"
    }
