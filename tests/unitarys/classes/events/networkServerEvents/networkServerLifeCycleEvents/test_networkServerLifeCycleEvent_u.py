"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerLifeCycleEvent
    target = NetworkServerTarget()
    mothers = (ClassLifeCycleEvent, NetworkServerEvent)
    defaultValues = {
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server life cycle event",
        "classDescription": "class contained all basic information/functinality of a network server life cycle event"
    }
