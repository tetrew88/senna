"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerInitialized
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server initialized event",
        "classDescription": "class contained all basic information/functinality of a network server initialized event"
    }
