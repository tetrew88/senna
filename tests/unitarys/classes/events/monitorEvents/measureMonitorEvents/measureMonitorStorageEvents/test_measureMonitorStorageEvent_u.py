"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStorageEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorStorageEvent, MeasureMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "measureMonitorStorageEvent",
        "event": "measure monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor storage event",
        "classDescription": "class contained all basic information/functinality of a measure monitor storage event"
    }