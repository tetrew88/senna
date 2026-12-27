"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTimeToLiveResetted
    target = SystemStockageTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemComponentTimeToLiveResetted, FolderTimeToLiveResetted, SystemStockageTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a system stockage time to live resetted event"
    }
