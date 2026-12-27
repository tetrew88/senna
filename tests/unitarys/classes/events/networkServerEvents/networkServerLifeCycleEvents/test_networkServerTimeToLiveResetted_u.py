"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTimeToLiveResetted
    target = NetworkServerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (NetworkServerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkServerLifeCycleEvent",
        "event": "network server time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a network server time to live resetted event"
    }
