"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryRegistered
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "measureHistoryStorageEvent",
        "event": "measure history registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history registered event",
        "classDescription": "class contained all basic information/functinality of a measure history registered event"
    }
