"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTimeToLiveUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentTimeToLiveUpdated, FolderTimeToLiveUpdated, SystemStockageLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage time to live updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage time to live updated event"
    }
