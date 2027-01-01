"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistorySaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistorySaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistorySaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistorySaved
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "measureHistoryStorageEvent",
        "event": "measure history saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history saved event",
        "classDescription": "class contained all basic information/functinality of a measure history saved event"
    }
