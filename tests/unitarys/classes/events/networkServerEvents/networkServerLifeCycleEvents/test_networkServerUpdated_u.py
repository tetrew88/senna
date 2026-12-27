"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server updated event",
        "classDescription": "class contained all basic information/functinality of a network server updated event"
    }
