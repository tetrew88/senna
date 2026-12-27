"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerOperationEvent
    target = NetworkServerTarget()
    mothers = (NetworkServerEvent,)
    defaultValues = {
        "networkServerClientName": "",
        "networkServerAction": "",
        "eventType": "networkServerOperationEvent",
        "event": "network server operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server operation event",
        "classDescription": "class contained all basic information/functinality of all network server operation event of the core"
    }
