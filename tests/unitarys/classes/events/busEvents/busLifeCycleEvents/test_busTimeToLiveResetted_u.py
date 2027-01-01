"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTimeToLiveResetted
    target = BusTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (BusTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "busLifeCycleEvent",
        "event": "bus time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a bus time to live resetted event"
    }
