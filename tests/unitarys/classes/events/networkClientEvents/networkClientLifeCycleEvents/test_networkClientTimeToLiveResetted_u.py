"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTimeToLiveResetted
    target = NetworkClientTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (NetworkClientTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "networkClientLifeCycleEvent",
        "event": "network client time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a network client time to live resetted event"
    }
