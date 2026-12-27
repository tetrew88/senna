"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerCreated
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server created event",
        "classDescription": "class contained all basic information/functinality of a network server created event"
    }
