"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorSaved
    target = MeasureMonitorTarget()
    mothers = (MonitorSaved, MeasureMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "measureMonitorStorageEvent",
        "event": "measure monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor saved event",
        "classDescription": "class contained all basic information/functinality of a measure monitor saved event"
    }