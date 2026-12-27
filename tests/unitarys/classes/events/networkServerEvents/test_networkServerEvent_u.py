"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerEvent
    target = NetworkServerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "networkServerEvent",
        "event": "network server event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server event",
        "classDescription": "class contained all basic information/functinality of all network server event of the core"
    }
