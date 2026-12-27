"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStopped
    target = NetworkServerTarget()
    mothers = (NetworkServerOperationEvent,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "stop",
        "eventType": "networkServerOperationEvent",
        "event": "network server stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server stopped event",
        "classDescription": "class contained all basic information/functinality of a network server stopped event"
    }
