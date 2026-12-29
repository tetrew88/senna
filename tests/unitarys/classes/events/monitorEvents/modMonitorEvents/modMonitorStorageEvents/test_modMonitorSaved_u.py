"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorSaved
    target = ModMonitorTarget()
    mothers = (MonitorSaved, ModMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "modMonitorStorageEvent",
        "event": "mod monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor saved event",
        "classDescription": "class contained all basic information/functinality of a mod monitor saved event"
    }
