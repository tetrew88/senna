"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTimeToLiveUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server time to live updated event",
        "classDescription": "class contained all basic information/functinality of a network server time to live updated event"
    }
