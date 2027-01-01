"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorLoaded
    target = MeasureMonitorTarget()
    mothers = (MonitorLoaded, MeasureMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "measureMonitorStorageEvent",
        "event": "measure monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a measure monitor loaded event"
    }