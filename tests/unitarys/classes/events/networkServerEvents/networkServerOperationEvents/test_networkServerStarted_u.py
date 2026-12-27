"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStarted
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationEvent,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "start",
        "eventType": "networkServerOperationEvent",
        "event": "network server started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server started event",
        "classDescription": "class contained all basic information/functinality of a network server started event"
    }
