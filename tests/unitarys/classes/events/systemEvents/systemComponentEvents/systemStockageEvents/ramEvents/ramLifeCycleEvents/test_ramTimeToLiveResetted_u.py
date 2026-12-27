"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTimeToLiveResetted
    target = RamTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemStockageTimeToLiveResetted, RamTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "ramLifeCycleEvent",
        "event": "ram time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a ram time to live resetted event"
    }
