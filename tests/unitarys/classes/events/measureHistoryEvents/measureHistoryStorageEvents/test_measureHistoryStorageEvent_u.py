"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryStorageEvent
    target = MeasureHistoryTarget()
    mothers = (ClassStorageEvent, MeasureHistoryEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "measureHistoryStorageEvent",
        "event": "measure history storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history storage event",
        "classDescription": "class contained all basic information/functinality of a measure history storage event"
    }
