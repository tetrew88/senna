"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTimeToLiveUpdated
    target = NetworkClientTarget()
    mothers = (NetworkClientLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client time to live updated event",
        "classDescription": "class contained all basic information/functinality of a network client time to live updated event"
    }
