"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorRegistered
    target = MeasureMonitorTarget()
    mothers = (MonitorRegistered, MeasureMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "measureMonitorStorageEvent",
        "event": "measure monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor registered event",
        "classDescription": "class contained all basic information/functinality of a measure monitor registered event"
    }