"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorUnregistered
    target = MeasureMonitorTarget()
    mothers = (MonitorUnregistered, MeasureMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "measureMonitorStorageEvent",
        "event": "measure monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a measure monitor unregistered event"
    }