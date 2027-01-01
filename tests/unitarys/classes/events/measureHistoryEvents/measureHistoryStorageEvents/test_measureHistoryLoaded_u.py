"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryLoaded
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "measureHistoryStorageEvent",
        "event": "measure history loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history loaded event",
        "classDescription": "class contained all basic information/functinality of a measure history loaded event"
    }
