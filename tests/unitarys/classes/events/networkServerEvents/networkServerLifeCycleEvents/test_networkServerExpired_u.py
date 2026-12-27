"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerExpired
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server expired event",
        "classDescription": "class contained all basic information/functinality of a network server expired event"
    }
