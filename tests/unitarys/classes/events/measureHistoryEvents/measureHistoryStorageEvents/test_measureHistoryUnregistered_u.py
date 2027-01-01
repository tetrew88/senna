"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryUnregistered
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "measureHistoryStorageEvent",
        "event": "measure history unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history unregistered event",
        "classDescription": "class contained all basic information/functinality of a measure history unregistered event"
    }
