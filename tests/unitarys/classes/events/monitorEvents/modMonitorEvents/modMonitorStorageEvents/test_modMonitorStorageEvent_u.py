"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorStorageEvent
    target = ModMonitorTarget()
    mothers = (MonitorStorageEvent, ModMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "modMonitorStorageEvent",
        "event": "mod monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor storage event",
        "classDescription": "class contained all basic information/functinality of a mod monitor storage event"
    }
